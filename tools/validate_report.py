from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path
from typing import Any, Iterator


ROOT = Path(__file__).resolve().parents[1]
DEFINITION = ROOT / "Mini_Demo.Report" / "definition"
PAGES_DIR = DEFINITION / "pages"
THEME_PATH = (
    ROOT
    / "Mini_Demo.Report"
    / "StaticResources"
    / "SharedResources"
    / "BaseThemes"
    / "Fluent2-CY26SU11.json"
)
SEMANTIC_MODEL = ROOT / "Mini_Demo.SemanticModel"
PAGE_NAMES = [
    "Home",
    "Products & Customers",
    "Geography & Shipping",
]
CHART_TYPES = {
    "lineChart",
    "barChart",
    "clusteredBarChart",
    "donutChart",
    "scatterChart",
    "filledMap",
    "tableEx",
    "pivotTable",
}


def fail(message: str) -> None:
    raise AssertionError(message)


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}")


def walk(value: Any) -> Iterator[Any]:
    yield value
    if isinstance(value, dict):
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def model_symbols() -> dict[str, set[str]]:
    symbols: dict[str, set[str]] = {}
    for path in (SEMANTIC_MODEL / "definition" / "tables").glob("*.tmdl"):
        text = path.read_text(encoding="utf-8")
        names: set[str] = set()
        for quoted, unquoted in re.findall(
            r"^\s*(?:column|measure)\s+(?:'([^']+)'|([^\s=]+))",
            text,
            flags=re.MULTILINE,
        ):
            names.add(quoted or unquoted)
        symbols[path.stem] = names
    return symbols


def check_model_references(value: Any, symbols: dict[str, set[str]], context: str) -> None:
    for node in walk(value):
        if not isinstance(node, dict):
            continue
        for kind in ("Column", "Measure"):
            expression = node.get(kind)
            if not isinstance(expression, dict):
                continue
            source_ref = expression.get("Expression", {}).get("SourceRef", {})
            table = source_ref.get("Entity")
            prop = expression.get("Property")
            if table and prop:
                if table not in symbols:
                    fail(f"{context}: unknown model table {table!r}")
                if prop not in symbols[table]:
                    fail(f"{context}: unknown {kind.lower()} {table}[{prop}]")


def alt_text(container: dict[str, Any]) -> str | None:
    if "visualGroup" in container:
        general = (
            container.get("visualGroup", {})
            .get("objects", {})
            .get("general", [])
        )
        for item in general:
            value = item.get("properties", {}).get("altText")
            if isinstance(value, str):
                return value
        return None
    general = (
        container.get("visual", {})
        .get("visualContainerObjects", {})
        .get("general", [])
    )
    for item in general:
        value = item.get("properties", {}).get("altText")
        if isinstance(value, dict):
            return (
                value.get("expr", {})
                .get("Literal", {})
                .get("Value", "")
                .strip("'")
            )
    return None


def rectangles_overlap(left: dict[str, Any], right: dict[str, Any]) -> bool:
    return (
        left["x"] < right["x"] + right["width"]
        and right["x"] < left["x"] + left["width"]
        and left["y"] < right["y"] + right["height"]
        and right["y"] < left["y"] + left["height"]
    )


def compare_semantic_model(baseline_zip: Path) -> tuple[int, bool]:
    prefix = "Mini_Demo.SemanticModel/"
    excluded = ".pbi/localSettings.json"
    current: dict[str, bytes] = {}
    for path in SEMANTIC_MODEL.rglob("*"):
        if path.is_file():
            current[path.relative_to(ROOT).as_posix()] = path.read_bytes()

    with zipfile.ZipFile(baseline_zip) as archive:
        original = {
            name.replace("\\", "/"): archive.read(name)
            for name in archive.namelist()
            if name.replace("\\", "/").startswith(prefix)
            and not name.endswith("/")
        }

    def relative(name: str) -> str:
        return name.replace("\\", "/").split(prefix, 1)[-1]

    original_by_relative = {relative(name): value for name, value in original.items()}
    current_by_relative = {
        name.split(prefix, 1)[-1]: value
        for name, value in current.items()
        if name.startswith(prefix)
    }
    local_settings_changed = (
        excluded in current_by_relative
        and excluded in original_by_relative
        and current_by_relative[excluded] != original_by_relative[excluded]
    )
    current_by_relative.pop(excluded, None)
    original_by_relative.pop(excluded, None)
    if current_by_relative.keys() != original_by_relative.keys():
        fail("Semantic-model file set changed from the pre-dashboard backup.")
    changed = [
        name
        for name, data in current_by_relative.items()
        if hashlib.sha256(data).digest()
        != hashlib.sha256(original_by_relative[name]).digest()
    ]
    if changed:
        fail("Semantic-model files changed: " + ", ".join(sorted(changed)))
    return len(current_by_relative), local_settings_changed


def slicer_fields(visuals: list[dict[str, Any]]) -> set[str]:
    fields: set[str] = set()
    for container in visuals:
        for node in walk(container):
            if not isinstance(node, dict) or not isinstance(node.get("Column"), dict):
                continue
            column = node["Column"]
            table = (
                column.get("Expression", {})
                .get("SourceRef", {})
                .get("Entity")
            )
            prop = column.get("Property")
            if table in {"Dim_Date", "Dim_Geography", "Dim_Customer", "Dim_Product"} and prop:
                fields.add(prop)
    return fields


def validate(baseline_zip: Path | None) -> None:
    pages_metadata = load_json(PAGES_DIR / "pages.json")
    page_order = pages_metadata.get("pageOrder", [])
    if len(page_order) != len(PAGE_NAMES):
        fail("Expected exactly three report pages.")

    pages: list[tuple[str, dict[str, Any], list[dict[str, Any]]]] = []
    visual_names: set[str] = set()
    total_visuals = 0
    chart_pairs_checked = 0
    symbols = model_symbols()

    for page_id in page_order:
        page_folder = PAGES_DIR / page_id
        page = load_json(page_folder / "page.json")
        if page.get("width") != 1920 or page.get("height") != 1080:
            fail(f"{page.get('displayName')}: canvas is not 1920x1080.")
        page_name = page.get("displayName", page_id)
        visuals: list[dict[str, Any]] = []
        chart_visuals: list[dict[str, Any]] = []
        for path in (page_folder / "visuals").glob("*/visual.json"):
            container = load_json(path)
            name = container.get("name", "")
            if not re.fullmatch(r"[0-9a-f]{20}", name):
                fail(f"{page_name}: invalid visual id {name!r}")
            if name in visual_names:
                fail(f"Visual id is duplicated across the report: {name}")
            visual_names.add(name)
            total_visuals += 1
            if not alt_text(container):
                fail(f"{page_name}: visual {name} has no alt text.")

            bounds = container["position"]
            x, y = bounds["x"], bounds["y"]
            width, height = bounds["width"], bounds["height"]
            if (
                x < 0
                or y < 0
                or x + width > page["width"]
                or y + height > page["height"]
            ):
                fail(f"{page_name}: visual {name} exceeds canvas bounds.")
            if "visual" in container:
                check_model_references(container, symbols, f"{page_name}/{name}")
                if (
                    not container.get("isHidden")
                    and container["visual"].get("visualType") in CHART_TYPES
                ):
                    chart_visuals.append(container)
            visuals.append(container)

        for index, left in enumerate(chart_visuals):
            for right in chart_visuals[index + 1 :]:
                if rectangles_overlap(left["position"], right["position"]):
                    fail(
                        f"{page_name}: chart visuals {left['name']} and "
                        f"{right['name']} overlap."
                    )
                chart_pairs_checked += 1
        pages.append((page_name, page, visuals))

    found_names = [name for name, _, _ in pages]
    if found_names != PAGE_NAMES:
        fail(f"Unexpected page order: {found_names!r}")
    if total_visuals < 90:
        fail(f"Expected a complete dashboard, found only {total_visuals} visuals.")

    if not any(
        item.get("name") == "aad40f4ca6216ac8b1c0"
        for item in pages[0][2]
    ):
        fail("The original Total Sales card was not preserved on Home.")

    required_slicers = {"Year", "Region", "Segment", "Category"}
    for page_name, _, visuals in pages:
        missing = required_slicers - slicer_fields(visuals)
        if missing:
            fail(f"{page_name}: shared slicers are missing {sorted(missing)}.")

    bookmarks = list((DEFINITION / "bookmarks").glob("*.bookmark.json"))
    if len(bookmarks) < len(PAGE_NAMES) * 3:
        fail(f"Expected at least {len(PAGE_NAMES) * 3} page bookmarks, found {len(bookmarks)}.")
    for path in bookmarks:
        bookmark = load_json(path)
        if not bookmark.get("explorationState", {}).get("activeSection"):
            fail(f"Bookmark {path.name} has no active page.")

    theme = load_json(THEME_PATH)
    if theme.get("dataColors", [None])[0] != "#0F766E":
        fail("The report theme does not use teal as its primary color.")
    if theme.get("background") != "#F7F5F0":
        fail("The report theme background is not #F7F5F0.")
    allowed_sizes = {12, 16, 28}
    sizes: set[int] = set()
    for node in walk(theme):
        if isinstance(node, dict):
            for key in ("fontSize", "titleFontSize", "labelFontSize"):
                value = node.get(key)
                if isinstance(value, (int, float)):
                    sizes.add(int(value))
    if not sizes.issubset(allowed_sizes):
        fail(f"Theme contains font sizes outside 12/16/28: {sorted(sizes)}")

    json_files = list(DEFINITION.rglob("*.json"))
    for path in json_files:
        load_json(path)

    model_file_count = None
    local_settings_changed = False
    if baseline_zip:
        model_file_count, local_settings_changed = compare_semantic_model(baseline_zip)

    print(
        f"Validated {len(PAGE_NAMES)} pages, {total_visuals} visuals, "
        f"{len(bookmarks)} bookmarks, and {chart_pairs_checked} chart pairs."
    )
    print(f"Parsed {len(json_files)} report JSON files; all visual model fields exist.")
    if model_file_count is not None:
        print(f"Verified all {model_file_count} semantic-model definition files are unchanged.")
    if local_settings_changed:
        print("Note: Power BI-managed .pbi/localSettings.json differs from the baseline; it was not edited by the report generator.")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--baseline-zip",
        type=Path,
        help="Optional pre-change project zip used to verify model immutability.",
    )
    args = parser.parse_args()
    try:
        validate(args.baseline_zip)
    except AssertionError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())