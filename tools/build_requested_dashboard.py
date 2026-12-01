from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

import build_report as pbir  # noqa: E402


DEFINITION = ROOT / "Mini_Demo.Report" / "definition"
PAGES_DIR = DEFINITION / "pages"
BOOKMARKS_DIR = DEFINITION / "bookmarks"
HOME_ID = "eff8f4d389a1b2675764"
SALES_ID = pbir.stable_id("superstore-insights:sales-products")
INSIGHTS_ID = pbir.stable_id("superstore-insights:customers-geography")
PAGE_IDS = {
    "Home": HOME_ID,
    "Sales": SALES_ID,
    "Insights": INSIGHTS_ID,
}

TEAL = "#0F766E"
COPPER = "#C2410C"
TEXT = "#1E293B"
MUTED = "#64748B"
WHITE = "#FFFFFF"
BACKGROUND = "#F7F5F0"
LIGHT_BORDER = "#E2E8F0"
FONT = "Segoe UI"

pbir.VISUAL_SCHEMA = (
    "https://developer.microsoft.com/json-schemas/fabric/item/report/"
    "definition/visualContainer/2.0.0/schema.json"
)
pbir.BOOKMARK_SCHEMA = (
    "https://developer.microsoft.com/json-schemas/fabric/item/report/"
    "definition/bookmark/2.2.0/schema.json"
)
pbir.PAGE_IDS = {
    "Home": HOME_ID,
    "Sales": SALES_ID,
    "Insights": INSIGHTS_ID,
}


def add_button(
    page: pbir.PageBuilder,
    key: str,
    label: str,
    x: int,
    y: int,
    width: int,
    height: int,
    alt: str,
    fill: str,
    text: str = TEXT,
    font_size: int = 14,
    bold: bool = False,
    action: tuple[str, str] | None = None,
    z: int = 10,
    hover: str | None = None,
    pressed: str | None = None,
    parent_group: str | None = None,
) -> str:
    visual_id = page.add_button(
        key,
        label,
        x,
        y,
        width,
        height,
        alt,
        fill_color=fill,
        text_color=text,
        font_size=font_size,
        bold=bold,
        action=action,
        z=z,
        parent_group=parent_group,
    )
    visual = page.visuals[-1]["visual"]
    fill_object = visual["objects"]["fill"]
    for state, state_color in (("hover", hover), ("press", pressed)):
        if state_color:
            fill_object.append(
                {
                    "properties": {
                        "show": pbir.literal("true"),
                        "fillColor": pbir.color(state_color),
                    },
                    "selector": {"id": state},
                }
            )
    return visual_id


class DashboardPage(pbir.PageBuilder):
    def __init__(self, display_name: str, page_id: str, active_nav: str | None):
        super().__init__(display_name, page_id, active_nav)

    def add_group(self) -> None:
        self.visuals.append(
            {
                "$schema": pbir.VISUAL_SCHEMA,
                "name": self.filter_group_id,
                "position": pbir.position(1520, 96, 376, 440, 200),
                "isHidden": True,
                "visualGroup": {
                    "displayName": "Filter drawer",
                    "groupMode": "ScaleMode",
                    "objects": {
                        "general": [
                            {
                                "properties": {
                                    "altText": "Filter drawer. Open and close with the Filters button."
                                }
                            }
                        ]
                    },
                },
            }
        )
        self.visual_ids.append(self.filter_group_id)

    def add_filter_drawer(self) -> None:
        self.add_group()
        add_button(
            self,
            "filter-drawer-surface",
            "",
            1520,
            96,
            376,
            440,
            "Filter drawer background",
            WHITE,
            z=201,
            parent_group=self.filter_group_id,
        )
        add_button(
            self,
            "filter-drawer-title",
            "Filters",
            1544,
            112,
            272,
            32,
            "Filter options",
            WHITE,
            text=TEXT,
            font_size=16,
            bold=True,
            z=202,
            parent_group=self.filter_group_id,
        )
        add_button(
            self,
            "filter-drawer-close",
            "×",
            1832,
            108,
            48,
            40,
            "Close filter drawer",
            WHITE,
            text=TEAL,
            font_size=20,
            action=("Bookmark", pbir.bookmark_id(self.page_id, "filters-closed")),
            z=203,
            hover="#E6F2F1",
            parent_group=self.filter_group_id,
        )
        for field in (
            ("Region", "Dim_Geography", "Region", 160),
            ("Segment", "Dim_Customer", "Segment", 288),
        ):
            label, table, column, y = field
            add_button(
                self,
                f"filter-{column.lower()}-label",
                label,
                1544,
                y,
                328,
                24,
                f"{label} filter heading",
                WHITE,
                text=MUTED,
                font_size=12,
                z=203,
                parent_group=self.filter_group_id,
            )
            self.add_slicer(
                f"filter-{column.lower()}",
                table,
                column,
                label,
                1544,
                y + 24,
                328,
                88,
                parent_group=self.filter_group_id,
            )

    def add_shell(self) -> None:
        if self.display_name == "Home":
            add_button(
                self,
                "home-logo",
                "SS",
                900,
                236,
                120,
                120,
                "Superstore Insights monogram logo",
                "#E6F2F1",
                text=TEAL,
                font_size=32,
                bold=True,
                z=5,
            )
            add_button(
                self,
                "home-headline",
                "Superstore Insights",
                360,
                390,
                1200,
                76,
                "Superstore Insights",
                BACKGROUND,
                text=TEXT,
                font_size=36,
                bold=True,
                z=5,
            )
            add_button(
                self,
                "home-subtitle",
                "A clear view of sales, profit, customers, and delivery.",
                440,
                478,
                1040,
                48,
                "A clear view of sales, profit, customers, and delivery.",
                BACKGROUND,
                text=MUTED,
                font_size=18,
                z=5,
            )
            add_button(
                self,
                "home-enter-dashboard",
                "Enter dashboard   →",
                710,
                584,
                500,
                80,
                "Enter the Sales and Products dashboard",
                TEAL,
                text=WHITE,
                font_size=20,
                bold=True,
                action=("PageNavigation", SALES_ID),
                z=5,
                hover=COPPER,
                pressed="#0B5F59",
            )
            add_button(
                self,
                "home-customers-geography",
                "Customers and Geography",
                760,
                692,
                400,
                60,
                "Open the Customers and Geography dashboard",
                WHITE,
                text=TEAL,
                font_size=16,
                action=("PageNavigation", INSIGHTS_ID),
                z=5,
                hover="#FFF7ED",
                pressed=COPPER,
            )
            add_button(
                self,
                "home-footer",
                "Sales  ·  Products  ·  Customers  ·  Geography",
                640,
                1000,
                640,
                24,
                "Sales, products, customers, and geography insights",
                BACKGROUND,
                text=MUTED,
                font_size=12,
                z=5,
            )
            return

        nav_items = (
            ("Home", "Home", HOME_ID, 96, 96),
            ("Sales", "Sales", SALES_ID, 204, 100),
            ("Insights", "Insights", INSIGHTS_ID, 316, 128),
        )
        add_button(
            self,
            "nav-logo",
            "SS",
            32,
            28,
            48,
            48,
            "Superstore Insights logo",
            "#E6F2F1",
            text=TEAL,
            font_size=16,
            bold=True,
            z=30,
        )
        for label, key, page_id, x, width in nav_items:
            active = self.active_nav == key
            add_button(
                self,
                f"nav-{key.lower()}",
                label,
                x,
                28,
                width,
                48,
                f"Go to the {label} page",
                TEAL if active else BACKGROUND,
                text=WHITE if active else MUTED,
                font_size=14,
                bold=active,
                action=("PageNavigation", page_id),
                z=30,
                hover=COPPER if active else "#E6F2F1",
                pressed="#0B5F59",
            )
        add_button(
            self,
            "page-heading",
            self.display_name,
            472,
            28,
            560,
            48,
            self.display_name,
            BACKGROUND,
            text=TEXT,
            font_size=20,
            bold=True,
            z=30,
        )
        self.add_slicer(
            "year-slicer",
            "Dim_Date",
            "Year",
            "Order year",
            1120,
            28,
            420,
            48,
            horizontal=True,
        )
        add_button(
            self,
            "filter-toggle",
            "Filters",
            1560,
            28,
            64,
            48,
            "Open the Region and Segment filter drawer",
            BACKGROUND,
            text=TEAL,
            font_size=12,
            bold=True,
            action=("Bookmark", pbir.bookmark_id(self.page_id, "filters-open")),
            z=30,
            hover="#E6F2F1",
            pressed="#0B5F59",
        )
        add_button(
            self,
            "reset-filters",
            "Reset filters",
            1640,
            28,
            256,
            48,
            "Clear Year, Region, and Segment selections",
            WHITE,
            text=TEAL,
            font_size=14,
            action=("Bookmark", pbir.bookmark_id(self.page_id, "reset-filters")),
            z=30,
            hover="#FFF7ED",
            pressed=COPPER,
        )
        self.add_filter_drawer()

    def write_bookmarks(self) -> None:
        if self.display_name != "Home":
            super().write_bookmarks()


def add_home(page: DashboardPage) -> None:
    page.add_shell()


def add_kpi_icon(page: DashboardPage, key: str, label: str, x: int, glyph: str) -> None:
    add_button(
        page,
        f"{key}-icon",
        glyph,
        x,
        116,
        36,
        36,
        label,
        "#E6F2F1",
        text=TEAL,
        font_size=16,
        bold=True,
        z=12,
    )


def add_sales_products(page: DashboardPage) -> None:
    page.add_shell()
    kpis = (
        ("sales", "Total Sales", "Total Sales", "Sales YoY %", "$", 24),
        ("profit", "Total Profit", "Total Profit", "Profit YoY %", "P", 496),
        ("margin", "Profit Margin %", "Profit Margin %", "Margin YoY %", "%", 968),
        ("orders", "Orders", "Orders", "Orders YoY %", "#", 1440),
    )
    for key, label, value, yoy, glyph, x in kpis:
        page.add_card(
            f"kpi-{key}",
            label,
            value,
            x,
            104,
            456,
            144,
            yoy_measure=yoy,
            non_filtering=True,
        )
        add_kpi_icon(page, f"kpi-{key}", label, x + 404, glyph)

    page.add_chart(
        "monthly-sales-trend",
        "lineChart",
        "Monthly sales and three-month moving average",
        "Monthly Total Sales and its three-month moving average.",
        24,
        264,
        1872,
        296,
        {
            "Category": (("Dim_Date", "Year-Month", False),),
            "Y": (
                ("_Measures", "Total Sales", True),
                ("_Measures", "Sales 3M Moving Avg", True),
            ),
        },
        chart_objects=pbir.line_style(True),
    )

    page.add_slicer(
        "selected-metric-slicer",
        "Selected Metric",
        "Selected Metric",
        "Choose the metric for the category chart",
        24,
        576,
        456,
        40,
    )
    metric_state = {
        "Category": pbir.axis("Category", ("Dim_Product", "Category", False))[
            "Category"
        ],
        "Y": {
            "projections": [
                pbir.projection("Selected Metric", "Selected Metric")
            ],
            "fieldParameters": [
                {
                    "parameterExpr": pbir.column_field(
                        "Selected Metric", "Selected Metric Fields"
                    ),
                    "index": 0,
                    "length": 1,
                    "sortDirection": "Descending",
                }
            ],
        },
    }
    page.add_visual(
        "selected-metric-by-category",
        "clusteredBarChart",
        24,
        632,
        456,
        424,
        "Selected Sales, Profit, Quantity, or Orders by product category.",
        title="Selected metric by category",
        query_state=metric_state,
        objects=pbir.chart_style(False, True),
        shadow=True,
    )

    page.add_chart(
        "subcategory-profit",
        "clusteredBarChart",
        "Profit by sub-category",
        "Total Profit by sub-category; losses are red.",
        496,
        576,
        456,
        480,
        {
            "Category": (("Dim_Product", "Sub-Category", False),),
            "Y": (("_Measures", "Total Profit", True),),
        },
        sort_measure="Total Profit",
        chart_objects=pbir.profit_color_objects(),
    )
    page.add_chart(
        "top-products",
        "tableEx",
        "Top ten products by sales",
        "Top ten products by sales with in-cell sales bars.",
        968,
        576,
        456,
        480,
        {
            "Values": (
                ("Dim_Product", "Product Name", False),
                ("_Measures", "Top 10 Products by Sales", True),
            )
        },
        sort_measure="Top 10 Products by Sales",
        top_n=("Dim_Product", "Product Name", "Total Sales", 10),
        chart_objects={
            "columnHeaders": [
                {
                    "properties": {
                        "fontFamily": pbir.text_literal(FONT),
                        "fontSize": pbir.literal("12D"),
                    }
                }
            ],
            "values": [
                {
                    "properties": {
                        "fontFamily": pbir.text_literal(FONT),
                        "fontSize": pbir.literal("12D"),
                    }
                }
            ],
        },
    )
    page.add_chart(
        "discount-profit-scatter",
        "scatterChart",
        "Average discount versus profit",
        "Average discount versus total profit by sub-category; bubble size represents sales.",
        1440,
        576,
        456,
        480,
        {
            "Details": (("Dim_Product", "Sub-Category", False),),
            "X": (("_Measures", "Avg Discount %", True),),
            "Y": (("_Measures", "Total Profit", True),),
            "Size": (("_Measures", "Total Sales", True),),
        },
        chart_objects={
            "legend": [{"properties": {"show": pbir.literal("false")}}],
            "labels": [
                {
                    "properties": {
                        "show": pbir.literal("true"),
                        "fontSize": pbir.literal("12D"),
                        "fontFamily": pbir.text_literal(FONT),
                    }
                }
            ],
            "dataPoint": [
                {
                    "properties": {
                        "fill": {
                            "solid": {
                                "color": pbir.conditional_color("Total Profit")
                            }
                        }
                    }
                }
            ],
        },
    )


def add_customers_geography(page: DashboardPage) -> None:
    page.add_shell()
    kpis = (
        ("customers", "Customers", "Customers", "C", 24),
        ("new-customers", "New Customers", "New Customers", "+", 496),
        ("returning-customers", "Returning Customers", "Returning Customers", "R", 968),
        ("orders-per-customer", "Orders per Customer", "Orders per Customer", "#", 1440),
    )
    for key, label, value, glyph, x in kpis:
        page.add_card(
            f"kpi-{key}",
            label,
            value,
            x,
            104,
            456,
            144,
        )
        add_kpi_icon(page, f"kpi-{key}", label, x + 404, glyph)

    page.add_chart(
        "sales-by-state",
        "filledMap",
        "Sales by state",
        "Filled map of Total Sales by state; tooltips include profit and margin.",
        24,
        264,
        1096,
        496,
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
            "legend": [{"properties": {"show": pbir.literal("true")}}],
        },
    )
    page.add_chart(
        "sales-by-region",
        "clusteredBarChart",
        "Sales by region",
        "Total Sales by region, highest to lowest.",
        1136,
        264,
        760,
        240,
        {
            "Category": (("Dim_Geography", "Region", False),),
            "Y": (("_Measures", "Total Sales", True),),
        },
        sort_measure="Total Sales",
        chart_objects=pbir.chart_style(False, True),
    )
    page.add_chart(
        "top-customers",
        "tableEx",
        "Top ten customers by sales",
        "Top ten customers ranked by Total Sales.",
        1136,
        520,
        760,
        240,
        {
            "Values": (
                ("Dim_Customer", "Customer Name", False),
                ("_Measures", "Total Sales", True),
            )
        },
        sort_measure="Total Sales",
        top_n=("Dim_Customer", "Customer Name", "Total Sales", 10),
        chart_objects={
            "columnHeaders": [
                {
                    "properties": {
                        "fontFamily": pbir.text_literal(FONT),
                        "fontSize": pbir.literal("12D"),
                    }
                }
            ],
            "values": [
                {
                    "properties": {
                        "fontFamily": pbir.text_literal(FONT),
                        "fontSize": pbir.literal("12D"),
                    }
                }
            ],
        },
    )
    page.add_chart(
        "sales-by-segment",
        "donutChart",
        "Sales mix by segment",
        "Share of Total Sales by customer segment.",
        24,
        776,
        896,
        280,
        {
            "Category": (("Dim_Customer", "Segment", False),),
            "Y": (("_Measures", "Total Sales", True),),
        },
        chart_objects=pbir.chart_style(False, True),
    )
    page.add_chart(
        "days-to-ship",
        "clusteredBarChart",
        "Average days to ship by mode",
        "Average calendar days from order to shipment for each ship mode.",
        936,
        776,
        960,
        280,
        {
            "Category": (("Fact_Orders", "Ship Mode", False),),
            "Y": (("_Measures", "Avg Days to Ship", True),),
        },
        sort_measure="Avg Days to Ship",
        chart_objects=pbir.chart_style(False, True),
    )


def write_pages_metadata(pages: list[DashboardPage]) -> None:
    pbir.write_json(
        PAGES_DIR / "pages.json",
        {
            "$schema": (
                "https://developer.microsoft.com/json-schemas/fabric/item/report/"
                "definition/pagesMetadata/1.1.0/schema.json"
            ),
            "pageOrder": [page.page_id for page in pages],
            "activePageName": HOME_ID,
        },
    )


def write_bookmarks_metadata(pages: list[DashboardPage]) -> None:
    names = []
    for page in pages:
        if page.display_name != "Home":
            names.extend(
                pbir.bookmark_id(page.page_id, key)
                for key in ("filters-open", "filters-closed", "reset-filters")
            )
    pbir.write_json(
        BOOKMARKS_DIR / "bookmarks.json",
        {
            "$schema": (
                "https://developer.microsoft.com/json-schemas/fabric/item/report/"
                "definition/bookmarksMetadata/1.0.0/schema.json"
            ),
            "items": [{"name": name} for name in names],
        },
    )


def build() -> None:
    pages = [
        DashboardPage("Home", HOME_ID, None),
        DashboardPage("Sales and Products dashboard", SALES_ID, "Sales"),
        DashboardPage(
            "Customers and Geography dashboard", INSIGHTS_ID, "Insights"
        ),
    ]
    for page in pages:
        if page.display_name == "Home":
            add_home(page)
        elif page.display_name == "Sales and Products dashboard":
            add_sales_products(page)
        else:
            add_customers_geography(page)
        page.finalize()

    write_pages_metadata(pages)
    write_bookmarks_metadata(pages)
    print(
        f"Generated {len(pages)} pages and "
        f"{sum(len(page.visuals) for page in pages)} visual containers."
    )


if __name__ == "__main__":
    build()
