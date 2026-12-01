from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFINITION = ROOT / "Mini_Demo.Report" / "definition"
PAGES_DIR = DEFINITION / "pages"
BOOKMARKS_DIR = DEFINITION / "bookmarks"
THEME_PATH = (
    ROOT
    / "Mini_Demo.Report"
    / "StaticResources"
    / "SharedResources"
    / "BaseThemes"
    / "Fluent2-CY26SU11.json"
)

CANVAS_WIDTH = 1920
CANVAS_HEIGHT = 1080
BACKGROUND = "#F7F5F0"
WHITE = "#FFFFFF"
TEAL = "#0F766E"
COPPER = "#C2410C"
TEXT = "#334155"
MUTED = "#64748B"
POSITIVE = "#15803D"
NEGATIVE = "#B91C1C"
FONT = "Segoe UI"
CONTENT_X = 244
CONTENT_WIDTH = 1652
GRID_GAP = 16
GRID_COLUMN_WIDTH = (CONTENT_WIDTH - 11 * GRID_GAP) / 12


def grid_x(start_column: int) -> int:
    return round(CONTENT_X + start_column * (GRID_COLUMN_WIDTH + GRID_GAP))


def grid_width(span: int) -> int:
    return round(span * GRID_COLUMN_WIDTH + (span - 1) * GRID_GAP)

PAGE_IDS = {
    "Home": "f388a8f6a05666366af4",
    "Products & Customers": "9b5e554f6c386d86190f",
    "Geography & Shipping": "a4bba4a33c58cbfa6a51",
}

VISUAL_SCHEMA = (
    "https://developer.microsoft.com/json-schemas/fabric/item/report/"
    "definition/visualContainer/2.15.0/schema.json"
)
PAGE_SCHEMA = (
    "https://developer.microsoft.com/json-schemas/fabric/item/report/"
    "definition/page/2.1.0/schema.json"
)
BOOKMARK_SCHEMA = (
    "https://developer.microsoft.com/json-schemas/fabric/item/report/"
    "definition/bookmark/2.1.0/schema.json"
)
BOOKMARKS_METADATA_SCHEMA = (
    "https://developer.microsoft.com/json-schemas/fabric/item/report/"
    "definition/bookmarksMetadata/1.0.0/schema.json"
)


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def stable_id(value: str) -> str:
    return hashlib.sha1(value.encode("utf-8")).hexdigest()[:20]


def literal(value: str) -> dict[str, Any]:
    return {"expr": {"Literal": {"Value": value}}}


def text_literal(value: str) -> dict[str, Any]:
    return literal("'" + value.replace("'", "''") + "'")


def color(value: str) -> dict[str, Any]:
    return {"solid": {"color": literal("'" + value + "'")}}


def column_field(table: str, prop: str, source: str | None = None) -> dict[str, Any]:
    source_ref = {"Source": source} if source else {"Entity": table}
    return {
        "Column": {
            "Expression": {"SourceRef": source_ref},
            "Property": prop,
        }
    }


def measure_field(prop: str, table: str = "_Measures", source: str | None = None) -> dict[str, Any]:
    source_ref = {"Source": source} if source else {"Entity": table}
    return {
        "Measure": {
            "Expression": {"SourceRef": source_ref},
            "Property": prop,
        }
    }


def projection(table: str, prop: str, is_measure: bool = False) -> dict[str, Any]:
    field = measure_field(prop, table) if is_measure else column_field(table, prop)
    return {
        "field": field,
        "queryRef": f"{table}.{prop}",
        "nativeQueryRef": prop,
        "active": True,
    }


def axis(role: str, *fields: tuple[str, str, bool]) -> dict[str, Any]:
    return {
        role: {
            "projections": [
                projection(table, prop, is_measure)
                for table, prop, is_measure in fields
            ]
        }
    }


def title_objects(title: str | None) -> dict[str, Any]:
    if not title:
        return {}
    return {
        "title": [
            {
                "properties": {
                    "show": literal("true"),
                    "text": text_literal(title),
                    "fontColor": color(TEXT),
                    "fontFamily": text_literal(FONT),
                    "fontSize": literal("16D"),
                    "titleWrap": literal("true"),
                }
            }
        ]
    }


def container_objects(
    alt_text: str,
    title: str | None,
    transparent: bool = False,
    with_shadow: bool = False,
) -> dict[str, Any]:
    background_color = BACKGROUND if transparent else WHITE
    objects: dict[str, Any] = {
        "general": [{"properties": {"altText": text_literal(alt_text)}}],
        "background": [
            {
                "properties": {
                    "show": literal("true"),
                    "color": color(background_color),
                    "transparency": literal("100D" if transparent else "0D"),
                }
            }
        ],
        "border": [
            {
                "properties": {
                    "show": literal("false"),
                    "radius": literal("12D"),
                }
            }
        ],
    }
    if with_shadow:
        objects["dropShadow"] = [{"properties": {"show": literal("true")}}]
    objects.update(title_objects(title))
    return objects


def position(x: int, y: int, width: int, height: int, z: int) -> dict[str, int]:
    return {
        "x": x,
        "y": y,
        "z": z,
        "height": height,
        "width": width,
        "tabOrder": z,
    }


class PageBuilder:
    def __init__(
        self,
        display_name: str,
        page_id: str,
        active_nav: str | None,
        hidden: bool = False,
        drillthrough: tuple[str, str] | None = None,
    ) -> None:
        self.display_name = display_name
        self.page_id = page_id
        self.active_nav = active_nav
        self.hidden = hidden
        self.drillthrough = drillthrough
        self.visuals: list[dict[str, Any]] = []
        self.visual_ids: list[str] = []
        self.no_filter_sources: list[str] = []
        self.filter_group_id = stable_id(f"{page_id}:filter-panel-group")

    def add_visual(
        self,
        key: str,
        visual_type: str,
        x: int,
        y: int,
        width: int,
        height: int,
        alt_text: str,
        title: str | None = None,
        query_state: dict[str, Any] | None = None,
        objects: dict[str, Any] | None = None,
        filters: list[dict[str, Any]] | None = None,
        transparent: bool = False,
        shadow: bool = False,
        z: int = 0,
        parent_group: str | None = None,
        sync_group: dict[str, Any] | None = None,
        drill_filter_other_visuals: bool = True,
    ) -> str:
        visual_id = (
            "aad40f4ca6216ac8b1c0"
            if self.display_name == "Overview" and key == "kpi-sales-value"
            else stable_id(f"{self.page_id}:{key}")
        )
        visual: dict[str, Any] = {
            "visualType": visual_type,
            "drillFilterOtherVisuals": drill_filter_other_visuals,
        }
        if query_state:
            visual["query"] = {"queryState": query_state}
        if objects:
            visual["objects"] = objects
        visual["visualContainerObjects"] = container_objects(
            alt_text, title, transparent=transparent, with_shadow=shadow
        )

        container: dict[str, Any] = {
            "$schema": VISUAL_SCHEMA,
            "name": visual_id,
            "position": position(x, y, width, height, z),
            "visual": visual,
        }
        if filters:
            container["filterConfig"] = {"filters": filters}
        if parent_group:
            container["parentGroupName"] = parent_group
        if sync_group:
            container["visual"]["syncGroup"] = sync_group
        self.visuals.append(container)
        self.visual_ids.append(visual_id)
        return visual_id

    def add_button(
        self,
        key: str,
        label: str,
        x: int,
        y: int,
        width: int,
        height: int,
        alt_text: str,
        fill_color: str = WHITE,
        text_color: str = TEXT,
        font_size: int = 12,
        bold: bool = False,
        action: tuple[str, str] | None = None,
        z: int = 20,
        parent_group: str | None = None,
    ) -> str:
        visual_id = stable_id(f"{self.page_id}:{key}")
        button_objects: dict[str, Any] = {
            "text": [
                {
                    "properties": {
                        "show": literal(bool_text(bool(label))),
                        "text": text_literal(label),
                        "fontFamily": text_literal(FONT),
                        "fontSize": literal(f"{font_size}D"),
                        "fontColor": color(text_color),
                        "bold": literal(bool_text(bold)),
                        "horizontalAlignment": text_literal("left"),
                        "verticalAlignment": text_literal("middle"),
                    }
                }
            ],
            "fill": [
                {
                    "properties": {
                        "show": literal("true"),
                        "fillColor": color(fill_color),
                    },
                    "selector": {"id": "default"},
                }
            ],
            "outline": [{"properties": {"show": literal("false")}}],
            "icon": [
                {
                    "properties": {
                        "show": literal("false"),
                        "shapeType": text_literal("blank"),
                    }
                }
            ],
        }
        visual: dict[str, Any] = {
            "visualType": "actionButton",
            "objects": button_objects,
            "drillFilterOtherVisuals": True,
            "visualContainerObjects": {
                "general": [
                    {"properties": {"altText": text_literal(alt_text)}}
                ]
            },
        }
        if action:
            action_type, action_target = action
            link_properties: dict[str, Any] = {
                "show": literal("true"),
                "type": text_literal(action_type),
            }
            if action_type == "PageNavigation":
                link_properties["navigationSection"] = text_literal(action_target)
            elif action_type == "Bookmark":
                link_properties["bookmark"] = text_literal(action_target)
            visual["visualContainerObjects"]["visualLink"] = [
                {"properties": link_properties}
            ]
        container: dict[str, Any] = {
            "$schema": VISUAL_SCHEMA,
            "name": visual_id,
            "position": position(x, y, width, height, z),
            "visual": visual,
        }
        if parent_group:
            container["parentGroupName"] = parent_group
        self.visuals.append(container)
        self.visual_ids.append(visual_id)
        return visual_id

    def add_group(self) -> None:
        self.visuals.append(
            {
                "$schema": VISUAL_SCHEMA,
                "name": self.filter_group_id,
                "position": position(1536, 88, 360, 500, 200),
                "isHidden": True,
                "visualGroup": {
                    "displayName": "Filter panel",
                    "groupMode": "ScaleMode",
                    "objects": {
                        "general": [
                            {
                                "properties": {
                                    "altText": "Filter panel, toggled by the Filters button"
                                }
                            }
                        ]
                    },
                },
            }
        )
        self.visual_ids.append(self.filter_group_id)

    def add_slicer(
        self,
        key: str,
        table: str,
        prop: str,
        label: str,
        x: int,
        y: int,
        width: int,
        height: int,
        parent_group: str | None = None,
        horizontal: bool = False,
    ) -> str:
        general_properties: dict[str, Any] = {}
        if horizontal:
            general_properties["orientation"] = text_literal("Horizontal")
        else:
            general_properties["mode"] = text_literal("Dropdown")
        objects: dict[str, Any] = {
            "general": [{"properties": general_properties}],
            "header": [{"properties": {"show": literal("false")}}],
            "selection": [
                {"properties": {"singleSelect": literal("false")}}
            ],
        }
        return self.add_visual(
            key=key,
            visual_type="slicer",
            x=x,
            y=y,
            width=width,
            height=height,
            alt_text=f"{label} slicer",
            title=None,
            query_state=axis("Values", (table, prop, False)),
            objects=objects,
            transparent=True,
            z=25 if not parent_group else 215,
            parent_group=parent_group,
            sync_group={
                "groupName": f"sync_{table}_{prop}".replace(" ", "_"),
                "fieldChanges": True,
                "filterChanges": True,
            },
        )

    def add_grouped_filter_controls(self) -> None:
        self.add_group()
        self.add_button(
            "filter-panel-background",
            "",
            1536,
            88,
            360,
            500,
            "White filter panel background",
            fill_color=WHITE,
            z=205,
            parent_group=self.filter_group_id,
        )
        self.add_button(
            "filter-panel-title",
            "Filters",
            1560,
            104,
            260,
            40,
            "Filter panel heading",
            fill_color=WHITE,
            text_color=TEXT,
            font_size=16,
            bold=True,
            z=210,
            parent_group=self.filter_group_id,
        )
        self.add_button(
            "filter-panel-close",
            "X",
            1852,
            104,
            28,
            40,
            "Close the filter panel",
            fill_color=BACKGROUND,
            text_color=MUTED,
            action=("Bookmark", bookmark_id(self.page_id, "filters-closed")),
            z=210,
            parent_group=self.filter_group_id,
        )
        self.add_slicer(
            "region-slicer",
            "Dim_Geography",
            "Region",
            "Region",
            1560,
            172,
            312,
            100,
            parent_group=self.filter_group_id,
        )
        self.add_button(
            "region-slicer-label",
            "Region",
            1560,
            148,
            312,
            20,
            "Region slicer label",
            fill_color=WHITE,
            text_color=MUTED,
            z=210,
            parent_group=self.filter_group_id,
        )
        self.add_slicer(
            "segment-slicer",
            "Dim_Customer",
            "Segment",
            "Segment",
            1560,
            306,
            312,
            100,
            parent_group=self.filter_group_id,
        )
        self.add_button(
            "segment-slicer-label",
            "Segment",
            1560,
            282,
            312,
            20,
            "Segment slicer label",
            fill_color=WHITE,
            text_color=MUTED,
            z=210,
            parent_group=self.filter_group_id,
        )
        self.add_slicer(
            "category-slicer",
            "Dim_Product",
            "Category",
            "Category",
            1560,
            440,
            312,
            100,
            parent_group=self.filter_group_id,
        )
        self.add_button(
            "category-slicer-label",
            "Category",
            1560,
            416,
            312,
            20,
            "Category slicer label",
            fill_color=WHITE,
            text_color=MUTED,
            z=210,
            parent_group=self.filter_group_id,
        )
    def add_shell(self) -> None:
        self.add_button(
            "sidebar-background",
            "",
            0,
            0,
            220,
            1080,
            "Sidebar background",
            fill_color=WHITE,
            z=1,
        )
        self.add_button(
            "sidebar-brand",
            "Sales Analytics",
            16,
            24,
            188,
            48,
            "Sales Analytics report brand",
            fill_color=WHITE,
            text_color=TEAL,
            font_size=16,
            bold=True,
            z=2,
        )
        nav_pages = [
            ("Home", "Home"),
            ("Products & Customers", "Products & Customers"),
            ("Geography & Shipping", "Geography & Shipping"),
        ]
        for index, (label, target_page) in enumerate(nav_pages):
            selected = self.active_nav is not None and target_page == self.active_nav
            self.add_button(
                f"nav-{target_page.lower()}",
                label,
                16,
                96 + index * 56,
                188,
                48,
                f"Navigate to the {label} page",
                fill_color=TEAL if selected else WHITE,
                text_color=WHITE if selected else MUTED,
                font_size=16,
                bold=selected,
                action=("PageNavigation", PAGE_IDS[target_page]),
                z=3 + index,
            )
        title_x = 356 if self.active_nav is None else 244
        title_width = 812 if self.active_nav is None else 900
        if self.active_nav is None:
            self.add_button(
                "back-button",
                "Back",
                244,
                24,
                96,
                56,
                "Return to the previous report page",
                fill_color=WHITE,
                text_color=TEAL,
                action=("Back", ""),
                z=30,
            )
        self.add_button(
            "page-title",
            self.display_name,
            title_x,
            24,
            title_width,
            56,
            f"{self.display_name} page title",
            fill_color=BACKGROUND,
            text_color=TEXT,
            font_size=28,
            bold=True,
            z=10,
        )
        self.add_slicer(
            "year-slicer",
            "Dim_Date",
            "Year",
            "Year",
            1184,
            24,
            420,
            56,
            horizontal=True,
        )
        self.add_button(
            "reset-filters",
            "Reset filters",
            1756,
            24,
            140,
            56,
            "Reset all report filters",
            fill_color=WHITE,
            text_color=TEXT,
            action=("Bookmark", bookmark_id(self.page_id, "reset-filters")),
            z=30,
        )
        self.add_button(
            "filters-open",
            "",
            1620,
            24,
            120,
            56,
            "Filter button background",
            fill_color=TEAL,
            text_color=WHITE,
            z=30,
        )
        self.add_button(
            "filter-panel-open-target",
            "Filters",
            1620,
            24,
            120,
            56,
            "Open the filter panel",
            fill_color=TEAL,
            text_color=WHITE,
            action=("Bookmark", bookmark_id(self.page_id, "filters-open")),
            z=31,
        )
        self.add_grouped_filter_controls()
    def add_card(
        self,
        key: str,
        label: str,
        value_measure: str,
        x: int,
        y: int,
        width: int = 401,
        height: int = 160,
        yoy_measure: str | None = None,
        spark_measure: str | None = None,
        non_filtering: bool = False,
    ) -> None:
        self.add_button(
            f"{key}-surface",
            "",
            x,
            y,
            width,
            height,
            f"{label} KPI card surface",
            fill_color=WHITE,
            z=5,
        )
        self.add_button(
            f"{key}-label",
            label,
            x + 16,
            y + 12,
            width - 32,
            24,
            f"{label} KPI label",
            fill_color=WHITE,
            text_color=MUTED,
            font_size=12,
            z=6,
        )
        value_id = self.add_visual(
            key=f"{key}-value",
            visual_type="cardVisual",
            x=x + 16,
            y=y + 38,
            width=width - 32,
            height=52,
            alt_text=f"{label} value",
            query_state=axis("Data", ("_Measures", value_measure, True)),
            objects={
                "label": [{"properties": {"show": literal("false")}}],
                "value": [
                    {
                        "properties": {
                            "show": literal("true"),
                            "fontSize": literal("28D"),
                            "fontFamily": text_literal(FONT),
                            "color": color(TEXT),
                        }
                    }
                ],
            },
            transparent=True,
            z=7,
        )
        sources = [value_id]
        if yoy_measure:
            self.add_button(
                f"{key}-yoy-label",
                "YoY",
                x + 16,
                y + 96,
                32,
                32,
                f"{label} year-over-year label",
                fill_color=WHITE,
                text_color=MUTED,
                font_size=12,
                z=8,
            )
            yoy_id = self.add_visual(
                key=f"{key}-yoy",
                visual_type="cardVisual",
                x=x + 48,
                y=y + 96,
                width=84,
                height=32,
                alt_text=f"{label} year-over-year percentage",
                query_state=axis("Data", ("_Measures", yoy_measure, True)),
                objects={
                    "label": [{"properties": {"show": literal("false")}}],
                    "value": [
                        {
                            "properties": {
                                "show": literal("true"),
                                "fontSize": literal("12D"),
                                "fontFamily": text_literal(FONT),
                                "color": conditional_color(yoy_measure),
                            }
                        }
                    ],
                },
                transparent=True,
                z=8,
            )
            sources.append(yoy_id)
        if spark_measure:
            spark_id = self.add_visual(
                key=f"{key}-sparkline",
                visual_type="lineChart",
                x=x + (146 if yoy_measure else 16),
                y=y + height - 72,
                width=width - (162 if yoy_measure else 32),
                height=56,
                alt_text=f"{label} monthly sparkline",
                query_state={
                    **axis("Category", ("Dim_Date", "Year-Month", False)),
                    **axis("Y", ("_Measures", spark_measure, True)),
                },
                objects={
                    "categoryAxis": [{"properties": {"show": literal("false")}}],
                    "valueAxis": [
                        {
                            "properties": {
                                "show": literal("false"),
                                "gridlineShow": literal("false"),
                            }
                        }
                    ],
                    "legend": [{"properties": {"show": literal("false")}}],
                    "labels": [{"properties": {"show": literal("false")}}],
                    "dataPoint": [
                        {
                            "properties": {"lineStyle": text_literal("solid")},
                            "selector": {
                                "metadata": f"_Measures.{spark_measure}"
                            },
                        }
                    ],
                },
                transparent=True,
                z=9,
            )
            sources.append(spark_id)
        if non_filtering:
            self.no_filter_sources.extend(sources)

    def add_chart(
        self,
        key: str,
        visual_type: str,
        title: str,
        alt_text: str,
        x: int,
        y: int,
        width: int,
        height: int,
        role_fields: dict[str, tuple[tuple[str, str, bool], ...]],
        sort_measure: str | None = None,
        top_n: tuple[str, str, int] | None = None,
        chart_objects: dict[str, Any] | None = None,
        z: int = 0,
    ) -> str:
        query_state: dict[str, Any] = {}
        for role, fields in role_fields.items():
            query_state.update(axis(role, *fields))
        visual_id = self.add_visual(
            key=key,
            visual_type=visual_type,
            x=x,
            y=y,
            width=width,
            height=height,
            alt_text=alt_text,
            title=title,
            query_state=query_state,
            objects=chart_objects or {},
            filters=[top_n_filter(*top_n)] if top_n else None,
            shadow=True,
            z=z,
        )
        if sort_measure:
            visual = self.visuals[-1]["visual"]
            visual["query"]["sortDefinition"] = {
                "sort": [
                    {
                        "field": measure_field(sort_measure),
                        "direction": "Descending",
                    }
                ],
                "isDefaultSort": True,
            }
        return visual_id

    def finalize(self) -> None:
        page_json: dict[str, Any] = {
            "$schema": PAGE_SCHEMA,
            "name": self.page_id,
            "displayName": self.display_name,
            "displayOption": "FitToPage",
            "height": CANVAS_HEIGHT,
            "width": CANVAS_WIDTH,
            "objects": {
                "background": [
                    {
                        "properties": {
                            "color": color(BACKGROUND),
                            "transparency": literal("0D"),
                        }
                    }
                ],
                "outspace": [
                    {
                        "properties": {
                            "color": color(BACKGROUND),
                            "transparency": literal("0D"),
                        }
                    }
                ],
            },
        }
        if self.hidden:
            page_json["visibility"] = "HiddenInViewMode"
        if self.drillthrough:
            table, prop = self.drillthrough
            page_json["pageBinding"] = {
                "type": "Drillthrough",
                "name": self.display_name,
                "parameters": [
                    {
                        "name": prop,
                        "fieldExpr": column_field(table, prop),
                    }
                ],
            }
        if self.no_filter_sources:
            interactions: list[dict[str, str]] = []
            for source in self.no_filter_sources:
                for target in self.visual_ids:
                    if source != target:
                        interactions.append(
                            {
                                "source": source,
                                "target": target,
                                "type": "NoFilter",
                            }
                        )
            page_json["visualInteractions"] = interactions

        page_path = PAGES_DIR / self.page_id / "page.json"
        write_json(page_path, page_json)
        visual_dir = PAGES_DIR / self.page_id / "visuals"
        for container in self.visuals:
            write_json(
                visual_dir / container["name"] / "visual.json",
                container,
            )
        active_visual_ids = set(self.visual_ids)
        for path in visual_dir.glob("*/visual.json"):
            if path.parent.name not in active_visual_ids:
                stale_visual = json.loads(path.read_text(encoding="utf-8"))
                stale_visual["isHidden"] = True
                write_json(path, stale_visual)
        self.write_bookmarks()

    def write_bookmarks(self) -> None:
        bookmark_specs = [
            ("filters-open", "Filters open", True, False, False, False),
            ("filters-closed", "Filters closed", True, False, False, True),
            ("reset-filters", "Reset filters", False, True, False, True),
        ]
        for key, display, suppress_data, suppress_display, suppress_active, hidden in bookmark_specs:
            name = bookmark_id(self.page_id, key)
            state: dict[str, Any] = {
                "version": "1.3",
                "activeSection": self.page_id,
                "filters": {"byName": {}},
                "sections": {
                    self.page_id: {
                        "filters": {"byName": {}},
                        "visualContainers": {},
                        "visualContainerGroups": {
                            self.filter_group_id: {"isHidden": hidden}
                        },
                    }
                },
            }
            bookmark = {
                "$schema": BOOKMARK_SCHEMA,
                "name": name,
                "displayName": f"{display} - {self.display_name}",
                "options": {
                    "suppressData": suppress_data,
                    "suppressDisplay": suppress_display,
                    "suppressActiveSection": suppress_active,
                    "targetVisualNames": [],
                },
                "explorationState": state,
            }
            write_json(
                BOOKMARKS_DIR / f"{name}.bookmark.json",
                bookmark,
            )


def bool_text(value: bool) -> str:
    return "true" if value else "false"


def bookmark_id(page_id: str, key: str) -> str:
    return stable_id(f"{page_id}:bookmark:{key}")


def conditional_color(measure: str) -> dict[str, Any]:
    ref = measure_field(measure)
    return {
        "expr": {
            "Conditional": {
                "Cases": [
                    {
                        "Condition": {
                            "Comparison": {
                                "ComparisonKind": 2,
                                "Left": ref,
                                "Right": {"Literal": {"Value": "0D"}},
                            }
                        },
                        "Value": {"Literal": {"Value": f"'{POSITIVE}'"}},
                    },
                    {
                        "Condition": {
                            "Comparison": {
                                "ComparisonKind": 3,
                                "Left": ref,
                                "Right": {"Literal": {"Value": "0D"}},
                            }
                        },
                        "Value": {"Literal": {"Value": f"'{NEGATIVE}'"}},
                    },
                ],
                "Default": {"Literal": {"Value": f"'{MUTED}'"}},
            }
        }
    }


def top_n_filter(table: str, prop: str, measure: str, count: int) -> dict[str, Any]:
    source = "t"
    return {
        "name": stable_id(f"topn:{table}:{prop}:{measure}:{count}"),
        "field": column_field(table, prop),
        "type": "TopN",
        "filter": {
            "Version": 2,
            "From": [{"Name": source, "Entity": table, "Type": 0}],
            "Where": [
                {
                    "Target": [measure_field(measure, source=source)],
                    "Condition": {"VisualTopN": {"ItemCount": count}},
                }
            ],
        },
        "howCreated": "User",
    }


def profit_color_objects() -> dict[str, Any]:
    return {
        "legend": [{"properties": {"show": literal("false")}}],
        "labels": [
            {
                "properties": {
                    "show": literal("true"),
                    "fontSize": literal("12D"),
                    "fontFamily": text_literal(FONT),
                    "color": color(TEXT),
                }
            }
        ],
        "dataPoint": [
            {
                "properties": {},
                "selector": {
                    "data": [{"dataViewWildcard": {"matchingOption": 1}}]
                },
            },
            {
                "properties": {
                    "fill": {
                        "solid": {
                            "color": {
                                "expr": {
                                    "Conditional": {
                                        "Cases": [
                                            {
                                                "Condition": {
                                                    "Comparison": {
                                                        "ComparisonKind": 3,
                                                        "Left": measure_field("Total Profit"),
                                                        "Right": {
                                                            "Literal": {
                                                                "Value": "0D"
                                                            }
                                                        },
                                                    }
                                                },
                                                "Value": {
                                                    "Literal": {
                                                        "Value": f"'{NEGATIVE}'"
                                                    }
                                                },
                                            }
                                        ],
                                        "Default": {
                                            "Literal": {"Value": f"'{TEAL}'"}
                                        },
                                    }
                                }
                            }
                        }
                    }
                },
                "selector": {
                    "data": [{"dataViewWildcard": {"matchingOption": 1}}]
                },
            },
        ],
    }


def chart_style(show_legend: bool = False, labels: bool = True) -> dict[str, Any]:
    return {
        "legend": [{"properties": {"show": literal(bool_text(show_legend))}}],
        "labels": [
            {
                "properties": {
                    "show": literal(bool_text(labels)),
                    "fontSize": literal("12D"),
                    "fontFamily": text_literal(FONT),
                    "color": color(TEXT),
                }
            }
        ],
        "categoryAxis": [
            {
                "properties": {
                    "fontSize": literal("12D"),
                    "fontFamily": text_literal(FONT),
                    "labelColor": color(MUTED),
                    "gridlineShow": literal("false"),
                    "showAxisTitle": literal("false"),
                }
            }
        ],
        "valueAxis": [
            {
                "properties": {
                    "fontSize": literal("12D"),
                    "fontFamily": text_literal(FONT),
                    "labelColor": color(MUTED),
                    "gridlineColor": color("#E2E8F0"),
                    "showAxisTitle": literal("false"),
                }
            }
        ],
    }


def line_style(show_legend: bool = True) -> dict[str, Any]:
    return {
        "legend": [{"properties": {"show": literal(bool_text(show_legend))}}],
        "labels": [{"properties": {"show": literal("false")}}],
        "categoryAxis": [
            {
                "properties": {
                    "fontSize": literal("12D"),
                    "fontFamily": text_literal(FONT),
                    "labelColor": color(MUTED),
                    "showAxisTitle": literal("false"),
                    "gridlineShow": literal("false"),
                }
            }
        ],
        "valueAxis": [
            {
                "properties": {
                    "fontSize": literal("12D"),
                    "fontFamily": text_literal(FONT),
                    "labelColor": color(MUTED),
                    "gridlineColor": color("#E2E8F0"),
                    "showAxisTitle": literal("false"),
                }
            }
        ],
        "dataPoint": [
            {
                "properties": {
                    "lineStyle": text_literal("solid"),
                    "strokeWidth": literal("2D"),
                },
                "selector": {"metadata": "_Measures.Total Sales"},
            },
            {
                "properties": {
                    "lineStyle": text_literal("solid"),
                    "strokeWidth": literal("2D"),
                },
                "selector": {"metadata": "_Measures.Total Profit"},
            },
            {
                "properties": {
                    "lineStyle": text_literal("dashed"),
                    "strokeWidth": literal("2D"),
                },
                "selector": {"metadata": "_Measures.Sales 3M Moving Avg"},
            },
        ],
    }


def add_overview(page: PageBuilder) -> None:
    page.add_card("kpi-sales", "Total Sales", "Total Sales", grid_x(0), 96, grid_width(3), 168, "Sales YoY %", "Total Sales", True)
    page.add_card("kpi-profit", "Total Profit", "Total Profit", grid_x(3), 96, grid_width(3), 168, "Profit YoY %", "Total Profit", True)
    page.add_card("kpi-margin", "Profit Margin %", "Profit Margin %", grid_x(6), 96, grid_width(3), 168, "Margin YoY %", "Profit Margin %", True)
    page.add_card("kpi-orders", "Orders", "Orders", grid_x(9), 96, grid_width(3), 168, "Orders YoY %", "Orders", True)

    page.add_chart(
        "sales-profit-trend",
        "lineChart",
        "Sales grow every year, profit lags behind",
        "Monthly sales, profit and three-month moving-average trend",
        CONTENT_X,
        280,
        CONTENT_WIDTH,
        380,
        {
            "Category": (("Dim_Date", "Year-Month", False),),
            "Y": (
                ("_Measures", "Total Sales", True),
                ("_Measures", "Total Profit", True),
                ("_Measures", "Sales 3M Moving Avg", True),
            ),
        },
        chart_objects=line_style(True),
    )
    page.add_chart(
        "sales-by-category",
        "clusteredBarChart",
        "Technology leads sales, ahead of Furniture",
        "Sales by product category",
        grid_x(0),
        676,
        grid_width(6),
        380,
        {
            "Category": (("Dim_Product", "Category", False),),
            "Y": (("_Measures", "Total Sales", True),),
        },
        sort_measure="Total Sales",
        chart_objects=chart_style(False, True),
    )
    page.add_chart(
        "top-states",
        "clusteredBarChart",
        "California leads state sales",
        "Top five states by total sales",
        grid_x(6),
        676,
        grid_width(6),
        380,
        {
            "Category": (("Dim_Geography", "State", False),),
            "Y": (("_Measures", "Total Sales", True),),
        },
        sort_measure="Total Sales",
        top_n=("Dim_Geography", "State", "Total Sales", 5),
        chart_objects=chart_style(False, True),
    )


def add_products_customers(page: PageBuilder) -> None:
    page.add_chart(
        "subcategory-profit",
        "clusteredBarChart",
        "Tables lead category losses; Copiers lead profits",
        "Profit by product sub-category, with loss-making categories in red",
        grid_x(0),
        96,
        grid_width(4),
        472,
        {
            "Category": (("Dim_Product", "Sub-Category", False),),
            "Y": (("_Measures", "Total Profit", True),),
        },
        sort_measure="Total Profit",
        chart_objects=profit_color_objects(),
    )
    page.add_chart(
        "discount-profit-scatter",
        "scatterChart",
        "Tables pair heavy discounts with the biggest loss",
        "Average discount versus total profit by sub-category",
        grid_x(4),
        96,
        grid_width(4),
        472,
        {
            "Details": (("Dim_Product", "Sub-Category", False),),
            "X": (("_Measures", "Avg Discount %", True),),
            "Y": (("_Measures", "Total Profit", True),),
            "Size": (("_Measures", "Total Sales", True),),
        },
        chart_objects={
            "legend": [{"properties": {"show": literal("false")}}],
            "categoryAxis": [{"properties": {"fontSize": literal("12D"), "fontFamily": text_literal(FONT)}}],
            "valueAxis": [{"properties": {"fontSize": literal("12D"), "fontFamily": text_literal(FONT), "gridlineColor": color("#E2E8F0")}}],
            "labels": [{"properties": {"show": literal("true"), "fontSize": literal("12D"), "fontFamily": text_literal(FONT)}}],
            "dataPoint": [{"properties": {"fill": {"solid": {"color": conditional_color("Total Profit")}}}}],
        },
    )
    page.add_chart(
        "top-products-profit",
        "clusteredBarChart",
        "Canon imageCLASS 2200 leads product profit",
        "Top ten products by total profit",
        grid_x(0),
        584,
        grid_width(4),
        472,
        {
            "Category": (("Dim_Product", "Product Name", False),),
            "Y": (("_Measures", "Total Profit", True),),
        },
        sort_measure="Total Profit",
        top_n=("Dim_Product", "Product Name", "Total Profit", 10),
        chart_objects=chart_style(False, True),
    )
    page.add_chart(
        "top-customers-sales",
        "clusteredBarChart",
        "Sean Miller leads customer sales",
        "Top ten customers by total sales",
        grid_x(4),
        584,
        grid_width(4),
        472,
        {
            "Category": (("Dim_Customer", "Customer Name", False),),
            "Y": (("_Measures", "Total Sales", True),),
        },
        sort_measure="Total Sales",
        top_n=("Dim_Customer", "Customer Name", "Total Sales", 10),
        chart_objects=chart_style(False, True),
    )
    page.add_chart(
        "segment-sales",
        "donutChart",
        "Consumer contributes about half of total sales",
        "Sales share by customer segment",
        grid_x(8),
        96,
        grid_width(4),
        472,
        {
            "Category": (("Dim_Customer", "Segment", False),),
            "Y": (("_Measures", "Total Sales", True),),
        },
        chart_objects=chart_style(False, True),
    )
    page.add_chart(
        "orders-trend",
        "lineChart",
        "Order volume climbed from 969 to 1,687",
        "Monthly order volume trend",
        grid_x(8),
        584,
        grid_width(4),
        472,
        {
            "Category": (("Dim_Date", "Year-Month", False),),
            "Y": (("_Measures", "Orders", True),),
        },
        chart_objects=line_style(False),
    )


def add_geography_shipping(page: PageBuilder) -> None:
    page.add_chart(
        "state-sales-map",
        "filledMap",
        "California is the largest state market",
        "Filled map of total sales by state",
        grid_x(0),
        96,
        1096,
        380,
        {
            "Category": (
                ("Dim_Geography", "Country", False),
                ("Dim_Geography", "State", False),
            ),
            "Gradient": (("_Measures", "Total Sales", True),),
            "Tooltips": (
                ("_Measures", "Total Sales", True),
                ("_Measures", "Total Profit", True),
                ("_Measures", "Profit Margin %", True),
            ),
        },
        chart_objects={
            "legend": [{"properties": {"show": literal("true")}}],
            "categoryLabels": [{"properties": {"show": literal("true"), "fontSize": literal("12D"), "fontFamily": text_literal(FONT)}}],
        },
    )
    page.add_chart(
        "regional-sales",
        "clusteredBarChart",
        "West leads regional sales",
        "Total sales by region",
        grid_x(8),
        96,
        grid_width(4),
        380,
        {
            "Category": (("Dim_Geography", "Region", False),),
            "Y": (("_Measures", "Total Sales", True),),
        },
        sort_measure="Total Sales",
        chart_objects=chart_style(False, True),
    )
    page.add_chart(
        "city-performance",
        "tableEx",
        "New York City leads sales; Los Angeles is second",
        "City sales and profit summary",
        grid_x(0),
        492,
        grid_width(5),
        564,
        {
            "Values": (
                ("Dim_Geography", "City", False),
                ("Dim_Geography", "State", False),
                ("_Measures", "Total Sales", True),
                ("_Measures", "Total Profit", True),
                ("_Measures", "Profit Margin %", True),
                ("_Measures", "Orders", True),
            ),
        },
        chart_objects={
            "columnHeaders": [{"properties": {"fontFamily": text_literal(FONT), "fontSize": literal("16D"), "fontColor": color(TEXT)}}],
            "values": [{"properties": {"fontFamily": text_literal(FONT), "fontSize": literal("16D"), "fontColor": color(MUTED)}}],
        },
        sort_measure="Total Sales",
    )
    page.add_chart(
        "ship-mode-mix",
        "donutChart",
        "Standard Class accounts for most orders",
        "Order mix by ship mode",
        grid_x(5),
        492,
        grid_width(3),
        564,
        {
            "Category": (("Fact_Orders", "Ship Mode", False),),
            "Y": (("_Measures", "Orders", True),),
        },
        chart_objects=chart_style(False, True),
    )
    page.add_chart(
        "ship-days-matrix",
        "pivotTable",
        "Ship mode matters more than region for delivery time",
        "Average days to ship by ship mode and region",
        grid_x(8),
        492,
        grid_width(4),
        564,
        {
            "Rows": (("Fact_Orders", "Ship Mode", False),),
            "Columns": (("Dim_Geography", "Region", False),),
            "Values": (
                ("_Measures", "Avg Days to Ship", True),
                ("_Measures", "Orders", True),
            ),
        },
        chart_objects={
            "rowHeaders": [{"properties": {"fontFamily": text_literal(FONT), "fontSize": literal("16D"), "fontColor": color(TEXT)}}],
            "columnHeaders": [{"properties": {"fontFamily": text_literal(FONT), "fontSize": literal("16D"), "fontColor": color(TEXT)}}],
            "values": [{"properties": {"fontFamily": text_literal(FONT), "fontSize": literal("16D"), "fontColor": color(MUTED), "backColor": color("#CCE7E4")}}],
        },
    )


def add_product_detail(page: PageBuilder) -> None:
    page.add_card("product-sales", "Total Sales", "Total Sales", grid_x(0), 96, grid_width(3), 160)
    page.add_card("product-profit", "Total Profit", "Total Profit", grid_x(3), 96, grid_width(3), 160)
    page.add_card("product-margin", "Profit Margin %", "Profit Margin %", grid_x(6), 96, grid_width(3), 160)
    page.add_card("product-quantity", "Total Quantity", "Total Quantity", grid_x(9), 96, grid_width(3), 160)
    page.add_chart(
        "product-monthly-trend",
        "lineChart",
        "Monthly sales and profit for the selected product",
        "Sales and profit by month for the selected product",
        CONTENT_X,
        272,
        1096,
        380,
        {
            "Category": (("Dim_Date", "Year-Month", False),),
            "Y": (
                ("_Measures", "Total Sales", True),
                ("_Measures", "Total Profit", True),
            ),
        },
        chart_objects=line_style(True),
    )
    page.add_chart(
        "product-regional-sales",
        "clusteredBarChart",
        "Regional sales for the selected product",
        "Regional sales for the selected product",
        1356,
        272,
        540,
        380,
        {
            "Category": (("Dim_Geography", "Region", False),),
            "Y": (("_Measures", "Total Sales", True),),
        },
        sort_measure="Total Sales",
        chart_objects=chart_style(False, True),
    )
    page.add_chart(
        "product-state-table",
        "tableEx",
        "State performance for the selected product",
        "State-level sales and profit for the selected product",
        CONTENT_X,
        668,
        CONTENT_WIDTH,
        388,
        {
            "Values": (
                ("Dim_Geography", "State", False),
                ("_Measures", "Total Sales", True),
                ("_Measures", "Total Profit", True),
                ("_Measures", "Avg Discount %", True),
                ("_Measures", "Total Quantity", True),
            ),
        },
        chart_objects={
            "columnHeaders": [{"properties": {"fontFamily": text_literal(FONT), "fontSize": literal("16D"), "fontColor": color(TEXT)}}],
            "values": [{"properties": {"fontFamily": text_literal(FONT), "fontSize": literal("16D"), "fontColor": color(MUTED)}}],
        },
        sort_measure="Total Sales",
    )


def add_customer_detail(page: PageBuilder) -> None:
    page.add_card("customer-sales", "Total Sales", "Total Sales", grid_x(0), 96, grid_width(3), 160)
    page.add_card("customer-profit", "Total Profit", "Total Profit", grid_x(3), 96, grid_width(3), 160)
    page.add_card("customer-orders", "Orders", "Orders", grid_x(6), 96, grid_width(3), 160)
    page.add_card("customer-order-value", "Avg Order Value", "Avg Order Value", grid_x(9), 96, grid_width(3), 160)
    page.add_chart(
        "customer-monthly-trend",
        "lineChart",
        "Monthly sales for the selected customer",
        "Monthly sales and profit for the selected customer",
        CONTENT_X,
        272,
        1096,
        380,
        {
            "Category": (("Dim_Date", "Year-Month", False),),
            "Y": (
                ("_Measures", "Total Sales", True),
                ("_Measures", "Total Profit", True),
            ),
        },
        chart_objects=line_style(True),
    )
    page.add_chart(
        "customer-category-sales",
        "clusteredBarChart",
        "Category spend for the selected customer",
        "Sales by product category for the selected customer",
        1356,
        272,
        540,
        380,
        {
            "Category": (("Dim_Product", "Category", False),),
            "Y": (("_Measures", "Total Sales", True),),
        },
        sort_measure="Total Sales",
        chart_objects=chart_style(False, True),
    )
    page.add_chart(
        "customer-subcategory-table",
        "tableEx",
        "Sub-category performance for the selected customer",
        "Sub-category sales, profit and orders for the selected customer",
        CONTENT_X,
        668,
        CONTENT_WIDTH,
        388,
        {
            "Values": (
                ("Dim_Product", "Sub-Category", False),
                ("_Measures", "Total Sales", True),
                ("_Measures", "Total Profit", True),
                ("_Measures", "Profit Margin %", True),
                ("_Measures", "Orders", True),
            ),
        },
        chart_objects={
            "columnHeaders": [{"properties": {"fontFamily": text_literal(FONT), "fontSize": literal("16D"), "fontColor": color(TEXT)}}],
            "values": [{"properties": {"fontFamily": text_literal(FONT), "fontSize": literal("16D"), "fontColor": color(MUTED)}}],
        },
        sort_measure="Total Sales",
    )


def update_theme() -> None:
    theme = json.loads(THEME_PATH.read_text(encoding="utf-8"))
    theme.update(
        {
            "dataColors": [
                TEAL,
                COPPER,
                MUTED,
                "#99C7C2",
                "#F0B08D",
                POSITIVE,
                NEGATIVE,
            ],
            "foreground": TEXT,
            "foregroundNeutralSecondary": MUTED,
            "foregroundNeutralTertiary": "#CBD5E1",
            "foregroundNeutralLight": MUTED,
            "background": BACKGROUND,
            "backgroundLight": "#E7E4DE",
            "backgroundNeutral": "#E2E8F0",
            "backgroundDark": "#CBD5E1",
            "tableAccent": TEAL,
            "shapeStroke": "#E2E8F0",
            "disabledText": "#94A3B8",
            "good": POSITIVE,
            "neutral": MUTED,
            "bad": NEGATIVE,
            "textClasses": {
                "callout": {"fontSize": 28, "fontFace": FONT, "color": TEXT},
                "title": {"fontSize": 16, "fontFace": FONT, "color": TEXT},
                "header": {"fontSize": 16, "fontFace": FONT, "color": TEXT},
                "label": {"fontSize": 12, "fontFace": FONT, "color": MUTED},
            },
        }
    )

    def normalize_theme(value: Any, key: str = "") -> Any:
        if isinstance(value, dict):
            return {k: normalize_theme(v, k) for k, v in value.items()}
        if isinstance(value, list):
            return [normalize_theme(item, key) for item in value]
        if key in {"fontFace", "fontFamily"} and isinstance(value, str):
            return FONT
        if key in {"fontSize", "titleFontSize", "labelFontSize"} and isinstance(value, (int, float)):
            return 12
        return value

    theme = normalize_theme(theme)
    theme["textClasses"] = {
        "callout": {"fontSize": 28, "fontFace": FONT, "color": TEXT},
        "title": {"fontSize": 16, "fontFace": FONT, "color": TEXT},
        "header": {"fontSize": 16, "fontFace": FONT, "color": TEXT},
        "label": {"fontSize": 12, "fontFace": FONT, "color": MUTED},
    }
    write_json(THEME_PATH, theme)


def write_pages_metadata(pages: list[PageBuilder]) -> None:
    write_json(
        PAGES_DIR / "pages.json",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.1.0/schema.json",
            "pageOrder": [page.page_id for page in pages],
            "activePageName": pages[0].page_id,
        },
    )


def write_bookmarks_metadata(pages: list[PageBuilder]) -> None:
    names: list[str] = []
    for page in pages:
        names.extend(
            bookmark_id(page.page_id, key)
            for key in ("filters-open", "filters-closed", "reset-filters")
        )
    write_json(
        BOOKMARKS_DIR / "bookmarks.json",
        {
            "$schema": BOOKMARKS_METADATA_SCHEMA,
            "items": [{"name": name} for name in names],
        },
    )


def write_optional_title_measures() -> None:
    dax = """// Suggestions only. These measures are not imported into the semantic model.
// Add them manually only if dynamic visual titles are desired.

Title - Top Category =
VAR _top =
    TOPN(1, VALUES('Dim_Product'[Category]), [Total Sales], DESC)
RETURN
    CONCATENATEX(_top, 'Dim_Product'[Category], ", ") & " leads sales"

Title - Top State =
VAR _top =
    TOPN(1, VALUES('Dim_Geography'[State]), [Total Sales], DESC)
RETURN
    CONCATENATEX(_top, 'Dim_Geography'[State], ", ") & " leads state sales"

Title - Top Product by Profit =
VAR _top =
    TOPN(1, VALUES('Dim_Product'[Product Name]), [Total Profit], DESC)
RETURN
    CONCATENATEX(_top, 'Dim_Product'[Product Name], ", ") & " leads product profit"

Title - Top Customer =
VAR _top =
    TOPN(1, VALUES('Dim_Customer'[Customer Name]), [Total Sales], DESC)
RETURN
    CONCATENATEX(_top, 'Dim_Customer'[Customer Name], ", ") & " leads customer sales"

Title - Top Region =
VAR _top =
    TOPN(1, VALUES('Dim_Geography'[Region]), [Total Sales], DESC)
RETURN
    CONCATENATEX(_top, 'Dim_Geography'[Region], ", ") & " leads regional sales"
"""
    (ROOT / "tools" / "optional_title_measures.dax").write_text(
        dax, encoding="utf-8"
    )


def build() -> None:
    pages = [
        PageBuilder("Home", PAGE_IDS["Home"], "Home"),
        PageBuilder(
            "Products & Customers",
            PAGE_IDS["Products & Customers"],
            "Products & Customers",
        ),
        PageBuilder(
            "Geography & Shipping",
            PAGE_IDS["Geography & Shipping"],
            "Geography & Shipping",
        ),
    ]
    add_functions = {
        "Home": add_overview,
        "Products & Customers": add_products_customers,
        "Geography & Shipping": add_geography_shipping,
    }

    for page in pages:
        page.add_shell()
        add_functions[page.display_name](page)
        page.finalize()

    write_pages_metadata(pages)
    write_bookmarks_metadata(pages)
    update_theme()
    write_optional_title_measures()
    print(
        f"Generated {len(pages)} pages and "
        f"{sum(len(page.visuals) for page in pages)} visual containers."
    )


if __name__ == "__main__":
    build()
