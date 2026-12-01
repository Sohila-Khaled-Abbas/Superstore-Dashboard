# Project guide

This project is a 4K Power BI report named `Mini_Demo`, presented as **Superstore Insights**. It combines an interactive report, an editable semantic model, a packaged PBIX, a sample retail dataset, and reusable report assets.

## Dashboard pages

| Page | Purpose |
|---|---|
| **Home** | Headline KPIs, dataset coverage and model metadata, and navigation into the analysis pages. |
| **Executive Overview** | Sales, profit, margin, and distinct-order KPIs; a monthly metric-switching trend; top products, category mix, leading states, and customer segments. |
| **Profit Drivers** | Profit, margin, average discount, and loss-making-order KPIs; sub-category profitability, discount-margin analysis, top/bottom profit SKUs, and a prescriptive playbook. |

All three pages use a 3840 × 2160 canvas. The report definition includes HTML Content and Deneb custom visuals, native visuals, slicers, action buttons, themes, SVG icons, and background resources.

## Page layout and interactions

The Executive Overview's main chart can switch between Total Sales, Total Profit, and Orders. Supporting visuals compare the top five products, sales by category, the five leading states, and sales by customer segment. The Profit Drivers page pairs its KPI row with a sub-category profit-and-margin comparison, a discount-margin cliff, the five strongest and weakest profit SKUs, and a recommendation panel.

The analysis pages share year, region, segment, and category filters in a filter drawer. Users can reset filters and select chart marks to cross-filter other visuals. The Home page introduces the report and describes the basic flow: choose a year, open the drawer for more filters, and click a chart to filter the page.

The repository's [dashboard screenshots](../images/) and [dashboard recording](../video/Live-Dashboard.mp4) provide visual references for these layouts. The captures show a static filter state and are not a substitute for checking the live report. See [Media, screenshots & previews](media-and-preview.md) for the available assets and how to update them.

> [!NOTE]
> Before editing visual geometry by hand, compare the change in Power BI Desktop. The serialized PBIP JSON records positions and tab order, but Power BI Desktop remains the source of truth for visual rendering and grouping.

For details on editing Deneb specifications and HTML measures, using filter bookmarks, and maintaining the design system, see [Visuals, bookmarks & design](visuals-and-design.md).

The standalone [`html/home-page.html`](../html/home-page.html) is the design preview for the dashboard's Home landing page. Read the [dashboard landing-page guide](landing-page.md) for its layout, static sample values, and relationship to the interactive Power BI page.

## View the published report

Open the [live Power BI report](https://app.powerbi.com/view?r=eyJrIjoiMGM4MzYxZTktNjdmYS00MDM1LWIwZjItYzUzOGYxNjhjZDQ2IiwidCI6IjJiYjZlNWJjLWMxMDktNDdmYi05NDMzLWMxYzZmNGZhMzNmZiIsImMiOjl9).

To embed it on a site that permits Power BI embeds:

```html
<iframe
  title="Mini_Demo"
  width="600"
  height="373.5"
  src="https://app.powerbi.com/view?r=eyJrIjoiMGM4MzYxZTktNjdmYS00MDM1LWIwZjItYzUzOGYxNjhjZDQ2IiwidCI6IjJiYjZlNWJjLWMxMDktNDdmYi05NDMzLWMxYzZmNGZhMzNmZiIsImMiOjl9"
  frameborder="0"
  allowfullscreen="true">
</iframe>
```

The published report is public. Do not use a publish-to-web link for confidential or sensitive data. GitHub README pages do not render this iframe; use the live-report link instead.

## Open in Power BI Desktop

- **Packaged report:** Open [`report/Mini_Demo.pbix`](../report/Mini_Demo.pbix) for the single-file report.
- **Editable project:** Open [`report/Mini_Demo.pbip`](../report/Mini_Demo.pbip). The report and semantic model definitions are in [`report/Mini_Demo.Report/`](../report/Mini_Demo.Report/) and [`report/Mini_Demo.SemanticModel/`](../report/Mini_Demo.SemanticModel/).

The PBIP folders expose the report pages, model tables, relationships, and measures as project files. The PBIX is included as a packaged version for convenient viewing.

## Data source and portability

`Fact_Orders` is populated from [`data/Sample - Superstore.csv`](../data/Sample%20-%20Superstore.csv), sourced from the [Superstore Dataset - Final on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).

The M query currently points to the original author's absolute Windows file path. On a different computer, refresh will require repointing the query to the local CSV:

1. Open the PBIP project in Power BI Desktop.
2. Select **Transform data** and choose the `Fact_Orders` query.
3. Update the source step to reference the cloned [`data/Sample - Superstore.csv`](../data/Sample%20-%20Superstore.csv) file, or introduce a path parameter for the local environment.
4. Apply the changes and refresh the model.

The Power BI project files are intentionally preserved as supplied; the path limitation is documented here rather than edited in the model.

## Validate project files

From the repository root, run:

```powershell
python tools/validate_project.py
```

The standard-library-only check parses the PBIP, report and model JSON, verifies report-page structure, and checks the source CSV header. GitHub Actions runs the same check on pushes and pull requests. It does not open Power BI Desktop, refresh data, or validate the rendered appearance of visuals.

## Publish changes

Open the report in Power BI Desktop and use **Publish** to send it to the intended Power BI workspace. Confirm data-source credentials and refresh settings for that workspace. The public report linked above is published separately and may not match the exact revision in this repository.
