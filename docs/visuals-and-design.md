# Visuals, bookmarks & design

This guide explains how the existing custom visuals and filter-panel bookmarks are used in `Mini_Demo`, and how to edit them without losing the dashboard's shared visual language.

## Custom visual inventory

| Page | Deneb visuals | HTML Content visuals | Purpose |
|---|---:|---:|---|
| **Home** | 0 | 1 | Full-page branded landing experience |
| **Executive Overview** | 3 | 11 | Segment, state, and category analysis; KPI and supporting cards |
| **Profit Drivers** | 2 | 11 | Discount-tier and sub-category profitability; KPI and supporting cards |

These are custom visuals in the Power BI report, not stand-alone web pages. To render them, open the report in Power BI Desktop or Power BI Service in an environment where the Deneb and HTML Content visuals are available and permitted by the organization's Power BI administrator.

## Current page composition

The screenshots show the current analytical layout and are available as [Full HD references](../images/). The `-FHD` images are resampled 1920 × 1080 copies; the original captures remain alongside them. The [dashboard recording](../video/Live-Dashboard.mp4) is provided for additional context.

| Page | Visible analysis |
|:---|:---|
| **Home** | Five headline KPIs, dataset and model metadata, report-use prompts, and navigation to the analysis pages. |
| **Executive Overview** | Four KPI cards, a monthly chart with Sales/Profit/Orders selection, top-five products, category mix, top-five states, and segment mix. |
| **Profit Drivers** | Four KPI cards, a sub-category profit-and-margin chart, discount-margin cliff, top-five profit engines versus bottom-five drags, and a prescriptive playbook. |

The Executive Overview and Profit Drivers share a filter drawer for year, region, segment, and category. Reset and chart cross-filtering are part of the report workflow. Captured values are illustrative of one filter/refresh state and can differ from the live report.

### Maintain visual hierarchy

1. Keep background panels behind cards and charts by preserving the visual z-order.
2. Place navigation and filter controls where they appear in the intended tab sequence.
3. Avoid overlapping text or tooltips when resizing a visual on the 3840 × 2160 canvas.
4. Retest both pointer hover and keyboard selection after changing `tabOrder` or visual groups.
5. Keep the Home page as the active and landing page unless the report's opening experience is intentionally redesigned.

## Deneb: declarative chart specifications

The report uses Deneb with **Vega-Lite** specifications for five custom charts:

| Page | Analysis | Fields supplied to Deneb |
|---|---|---|
| Executive Overview | Customer-segment performance | `Segment`, `Total Sales`, `Total Profit`, `Profit Margin %` |
| Executive Overview | Sales by state | `State`, `Total Sales` |
| Executive Overview | Sales by product category | `Category`, `Total Sales` |
| Profit Drivers | Profitability by discount tier | `Discount Tier`, `Discount Tier Sort`, `Total Profit`, `Profit Margin %`, `Orders` |
| Profit Drivers | Profit by sub-category | `Sub-Category`, `Total Profit`, `Profit Margin %` |

The specifications use Vega-Lite marks, field encodings, sorting, calculated values, layered chart elements, and tooltip or selection settings. The discount-tier chart includes the separate sort field so the tiers appear in business order rather than alphabetically.

### Edit a Deneb visual

1. Open `Mini_Demo.pbix` or `Mini_Demo.pbip` in Power BI Desktop.
2. Select the Deneb visual and use its **Edit** action to open the specification editor.
3. Keep the fields used by the specification in the visual's data well. The Vega-Lite `data.name` is `dataset`; the field names in the specification must match the fields projected into that dataset.
4. Edit or validate the Vega-Lite JSON in Deneb, then apply the specification and check the rendered chart at report size.
5. Test tooltips, filtering, and selection/highlighting in both Power BI Desktop and the published report.

The report's specifications are serialized in each Deneb visual's `objects.vega` settings, in `report/Mini_Demo.Report/definition/pages/<page-id>/visuals/<visual-id>/visual.json`. The Deneb data bindings are stored alongside them in the visual query projections. Prefer editing the visual in Power BI Desktop rather than hand-editing serialized visual JSON.

## HTML Content: DAX-generated HTML and CSS

The report contains 23 HTML Content visual instances. Each visual receives a text measure from the `_Measures` table through the visual's `content` field. DAX evaluates in the current filter context and returns HTML markup; embedded CSS styles the result inside the visual.

Examples from the project include:

- **Home:** `Home HTML v2` builds the branded landing-page layout and formats report metadata and KPI values for display.
- **Reusable styling:** `HTML Base CSS` supplies shared card and typography styles; `HTML Filter Chip` creates a compact summary of active year, region, segment, and category filters.
- **Executive Overview:** HTML top bars, the overview banner, KPI cards, top-products content, and category/state/segment cards.
- **Profit Drivers:** a driver banner, profit/margin/discount/loss KPIs, sub-category and discount-cliff cards, top/bottom product comparisons, and a “what to do” panel.

The HTML measure definitions live in `report/Mini_Demo.SemanticModel/definition/tables/_Measures.tmdl`; the report visuals that consume them are defined under `report/Mini_Demo.Report/definition/pages/`.

### Edit an HTML visual

1. Find the visual's **HTML Content** custom visual in Power BI Desktop.
2. Check the `content` field binding to identify the `_Measures` measure that supplies its markup.
3. Edit the existing measure in the semantic model, keeping its output valid HTML and CSS and preserving its filter-aware DAX logic.
4. Preview at the visual's actual dimensions. HTML may wrap or clip differently when the visual size, report viewport, or rendering environment changes.
5. Retest interactive filters and bookmarks, since the text measure is recalculated in the active filter context.

Keep the HTML self-contained: the current report generates its markup in DAX rather than loading a web application. Avoid adding secrets or private information to HTML, external scripts, or links. Power BI custom-visual availability and rendering policies can vary between Desktop, Service, and organization tenants.

## Bookmarks: filter drawer states

The report has four bookmarks grouped under **Filter Drawer Toggles**:

| Report page | Closed state | Open state |
|---|---|---|
| Executive Overview | `Overview Filters Closed` | `Overview Filters Open` |
| Profit Drivers | `Drivers Filters Closed` | `Drivers Filters Open` |

The paired buttons show or hide each page's filter drawer, including its year, region, customer-segment, and product-category slicers. The bookmarks use `applyOnlyToTargetVisuals` and `suppressData`; they are designed to control the targeted drawer visuals without replacing the user's slicer selections. Each page has its own bookmark pair because the visual groups are page-specific.

### Maintain bookmark navigation

1. Open **View → Bookmarks** and **View → Selection** in Power BI Desktop.
2. On the relevant page, set the filter drawer and its containing group to the intended visible or hidden state.
3. Update the matching bookmark, keeping its page-specific target visual list and data-suppression behavior.
4. Test both open and close buttons with slicer selections applied. Confirm the drawer toggles while the selected filters remain intact.
5. If drawer visuals are added or replaced, update the matching bookmark target list and retest its action buttons.

Bookmark metadata and saved states are under `report/Mini_Demo.Report/definition/bookmarks/`. The report's four named states are also listed in `bookmarks/bookmarks.json`.

## Dashboard design system

The report uses a coordinated **warm-neutral, teal, and copper** visual system across its three 3840 × 2160 pages.

| Design token | Use |
|---|---|
| `#F7F5F0` | Warm report canvas |
| `#0F766E` | Primary teal for navigation, sales, and core KPIs |
| `#C2410C` | Copper accent for profit-driver emphasis and alerts |
| `#0F172A` | Primary high-contrast text |
| `#64748B` | Supporting labels and secondary text |
| Segoe UI | Shared visual and HTML typography |

The custom theme and report assets include a warm gradient, translucent white surfaces, rounded cards, subtle shadows, SVG navigation icons, and static or animated background artwork. Teal and copper distinguish analytical roles; charts use carefully layered marks, explicit sorting, and compact labels to make comparisons easier to scan.

The Home page uses an animated full-canvas HTML design, while the two analysis pages follow a consistent filter-drawer, banner, KPI, and chart/card layout. The standalone [`html/home-page.html`](../html/home-page.html) is its static 4K design preview; see the [dashboard landing-page guide](landing-page.md) for details and the distinction between the mockup and the live Power BI page.

### Design and accessibility checks

- Keep the page grid, visual spacing, and card hierarchy consistent across pages.
- Preserve the established palette and use color alongside labels or values to convey meaning.
- Check readability at the actual report page size and in the Power BI Service viewport.
- Maintain descriptive titles or alternative text for visuals and do not rely on color alone.
- Preview HTML animation and custom-visual rendering in the target Power BI environment.
- Remember that page dimensions and browser scaling affect the appearance of the 4K layout.
