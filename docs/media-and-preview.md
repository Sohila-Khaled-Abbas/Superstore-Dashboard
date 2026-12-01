# Media, screenshots & previews

This guide describes the repository's static and recorded dashboard assets and the standalone landing-page preview.

## Available media

| Asset | Purpose |
|---|---|
| [`images/Home-Page.png`](../images/Home-Page.png) | Original capture of the Power BI Home page |
| [`images/Executive-Overview.png`](../images/Executive-Overview.png) | Original capture of the Executive Overview page |
| [`images/Profit-Drivers.png`](../images/Profit-Drivers.png) | Original capture of the Profit Drivers page |
| [`video/Live-Dashboard.mp4`](../video/Live-Dashboard.mp4) | Recorded walkthrough of the interactive dashboard |
| [`html/home-page.html`](../html/home-page.html) | Standalone 4K design preview of the landing page |

The PNG files are visual references captured from the report. They reflect the filter, data, and page state present when they were exported. The MP4 recording demonstrates navigation and report interactions; it is not a live data connection.

## Capturing updated media

After updating a report page, refresh and validate the model in Power BI Desktop, then capture the updated page at the intended viewport.

1. Open [`report/Mini_Demo.pbix`](../report/Mini_Demo.pbix) or [`report/Mini_Demo.pbip`](../report/Mini_Demo.pbip).
2. Set a representative filter state and navigate to the target page.
3. Export or capture the page using the report's 3840 × 2160 canvas dimensions.
4. Save the PNG with the existing name in [`images/`](../images/):
   - `Home-Page.png`
   - `Executive-Overview.png`
   - `Profit-Drivers.png`
5. If the dashboard interaction changed substantially, replace or add a walkthrough recording under [`video/`](../video/) and document its filename.
6. Update README and guide links when an asset name or page purpose changes.

Do not present screenshots or recordings as a substitute for live validation. Visual values can change after data refreshes or filter selections.

## Standalone HTML preview

[`html/home-page.html`](../html/home-page.html) is a design-time 3840 × 2160 mockup. Open it directly in a modern browser; no build or package installation is required.

The mockup:

- Uses static sample values instead of live DAX results.
- Demonstrates the Superstore Insights brand, palette, and page hierarchy.
- Includes fixed canvas dimensions and may require browser zoom-out for a complete 4K view.
- Must be kept visually consistent with the real Power BI Home page when that is the goal.

Update the HTML preview and the Power BI `Home HTML v2` DAX measure separately. They are independent assets. Test both at their actual dimensions after changes.
