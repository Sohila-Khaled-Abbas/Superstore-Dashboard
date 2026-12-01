# Dashboard landing page

[`html/home-page.html`](../html/home-page.html) is the standalone 4K design preview for the **Home landing page** of the `Mini_Demo` Power BI dashboard. It introduces the report, surfaces headline KPIs and dataset context, and orients users to the Executive Overview and Profit Drivers pages.

## How it relates to the Power BI report

The HTML file is a visual design reference; it is not itself the interactive Power BI report or a web application. In Power BI, the actual **Home** report page renders its landing-page content in an HTML Content visual using the `_Measures[Home HTML v2]` measure. Native Power BI action buttons are separate report visuals.

This distinction matters:

- The standalone page's KPI and metadata values are written directly in its HTML. They are a design-time snapshot, not a live connection to the semantic model.
- The Power BI landing page uses DAX measures and the active report filter context to render its HTML content.
- The standalone navigation tabs and instructions are display-only HTML. Navigation, filtering, and cross-filtering are provided by Power BI visuals, buttons, and report interactions.

Do not treat the standalone values or refresh timestamp as current dashboard results. Update the illustrative values if the HTML mockup is reused in a presentation.

## Report screenshot and recording

The repository includes a screenshot of the actual Home report page at [1920 × 1080](../images/Home-Page-FHD.png), along with the [original capture](../images/Home-Page.png). The Full HD version is resampled from the original capture; it is not a new Power BI render. The [dashboard recording](../video/Live-Dashboard.mp4) is also included as a visual reference.

The screenshot is a static capture of one report state. Its values, selected page, and filter state may not match the live report after filters or data refreshes change.

## Page layout

| Section | Purpose |
|---|---|
| Brand and navigation bar | Establish the **Superstore Insights** identity and preview the three report pages. |
| Hero | Introduce the retail performance and margin analysis. |
| KPI strip | Show example Total Sales, Total Profit, Profit Margin, Orders, and Customers cards. |
| Dashboard information panel | Summarize the dataset, date coverage, refresh metadata, model shape, and report-use steps. |
| Page directory | Describe Home, Executive Overview, and Profit Drivers. |
| Footer | Identify the source model tables and explain the teal, copper, and slate color roles. |

## Visual design

The standalone page is designed for a fixed **3840 × 2160** canvas. Its HTML and CSS are self-contained, with inline SVG artwork and no application build step.

- **Palette:** warm neutral canvas (`#F7F5F0`), teal (`#0F766E`) for core sales and navigation, copper (`#C2410C`) for profit-driver emphasis, and slate for supporting context.
- **Composition:** a strong header and hero lead into five KPI chips, followed by a dashboard-information panel and three page cards.
- **Background:** soft teal/copper ambient orbs and a decorative rising trendline.
- **Motion:** CSS keyframes animate the gradient, background orbs, trendline, KPI chips, and entrance transitions.
- **Typography and surfaces:** Segoe UI, generous 4K-scale spacing, rounded white cards, subtle borders, and restrained shadows.
- **Accessibility cues:** semantic headings and regions, labelled SVG artwork, and a text legend that describes color meaning.

The canvas has fixed pixel dimensions and hidden overflow; it is a report-layout reference rather than a responsive general-purpose website. When previewing in a browser, use a large viewport or zoom out to inspect the full composition.

## Open and maintain the design

1. Open [`html/home-page.html`](../html/home-page.html) directly in a modern browser; it has no package installation or server requirement.
2. Edit the HTML and embedded `<style>` block to adjust the standalone layout.
3. Keep the 3840 × 2160 page geometry, design tokens, and report-page names aligned with the Power BI project when the mockup should reflect the current dashboard.
4. If updating the actual Power BI landing page, edit the `Home HTML v2` DAX measure in `_Measures.tmdl` through Power BI Desktop and separately test the Home page's native action buttons.
5. Preview both versions at report scale. Check text legibility, animation, and static sample values before sharing screenshots or publishing.

See [Visuals, bookmarks & design](visuals-and-design.md) for additional guidance on the HTML Content visual, Deneb charts, filter bookmarks, and shared design system.
