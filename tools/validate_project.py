from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "report" / "Mini_Demo.Report"
MODEL = ROOT / "report" / "Mini_Demo.SemanticModel"
PAGES = REPORT / "definition" / "pages"
SOURCE_CSV = ROOT / "data" / "Sample - Superstore.csv"
PBIP = ROOT / "report" / "Mini_Demo.pbip"
PBIX = ROOT / "report" / "Mini_Demo.pbix"
EXPECTED_CSV_COLUMNS = 21


def load_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def validate() -> None:
    required_paths = (
        PBIP,
        PBIX,
        REPORT / "definition.pbir",
        MODEL / "definition.pbism",
        MODEL / "definition" / "model.tmdl",
        SOURCE_CSV,
    )
    missing = [path.relative_to(ROOT) for path in required_paths if not path.is_file()]
    if missing:
        raise ValueError("Required project files are missing: " + ", ".join(map(str, missing)))

    load_json(PBIP)
    json_files = list(REPORT.rglob("*.json")) + list(MODEL.rglob("*.json"))
    for path in json_files:
        load_json(path)

    metadata = load_json(PAGES / "pages.json")
    if not isinstance(metadata, dict):
        raise ValueError("Report pages metadata must be a JSON object.")
    page_order = metadata.get("pageOrder")
    if not isinstance(page_order, list) or not page_order:
        raise ValueError("Report pages metadata must contain a non-empty pageOrder.")

    for page_id in page_order:
        if not isinstance(page_id, str):
            raise ValueError("Report page IDs must be strings.")
        page_path = PAGES / page_id / "page.json"
        page = load_json(page_path)
        if not isinstance(page, dict) or not page.get("displayName"):
            raise ValueError(f"Report page {page_id!r} is missing a display name.")
        if not (PAGES / page_id / "visuals").is_dir():
            raise ValueError(f"Report page {page_id!r} is missing its visuals directory.")

    with SOURCE_CSV.open(encoding="cp1252", newline="") as source_file:
        header = next(csv.reader(source_file), None)
    if header is None or len(header) != EXPECTED_CSV_COLUMNS:
        actual = 0 if header is None else len(header)
        raise ValueError(
            f"Expected {EXPECTED_CSV_COLUMNS} source-data columns, found {actual}."
        )

    print(
        f"Validated PBIP, {len(json_files)} report/model JSON files, "
        f"{len(page_order)} report pages, and {len(header)} CSV columns."
    )


if __name__ == "__main__":
    validate()
