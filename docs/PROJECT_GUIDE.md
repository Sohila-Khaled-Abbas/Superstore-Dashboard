# Project guide

This repository contains the editable Power BI project, a packaged report, the source CSV, and supporting report-generation and validation scripts.

## View the published report

Open the [live Power BI report](https://app.powerbi.com/view?r=eyJrIjoiMGM4MzYxZTktNjdmYS00MDM1LWIwZjItYzUzOGYxNjhjZDQ2IiwidCI6IjJiYjZlNWJjLWMxMDktNDdmYi05NDMzLWMxYzZmNGZhMzNmZiIsImMiOjl9).

To embed the published report on a site that permits Power BI embeds, use the following snippet:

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

The embedded report is publicly accessible. Avoid putting private or sensitive data in a report that uses a publish-to-web link.

## Open locally

- **Packaged report:** Open `Mini_Demo.pbix` in Power BI Desktop to view the bundled report.
- **Editable project:** Open `Mini_Demo.pbip` in Power BI Desktop. The report definition and semantic model are stored separately in `Mini_Demo.Report/` and `Mini_Demo.SemanticModel/`.

The PBIP format makes the report and model definitions inspectable in source control. The PBIX file is included as a convenient packaged copy.

## Data source and portability

The model's `Fact_Orders` Power Query expression currently reads the CSV from an absolute Windows path on the original author's machine. Refreshing the PBIP project on another computer will require repointing the query to that computer's copy of `Sample - Superstore.csv`.

The CSV is from the [Superstore Dataset - Final on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final). Check the Kaggle dataset page for its current attribution and reuse terms.

To refresh after cloning:

1. Open the PBIP project in Power BI Desktop.
2. Open **Transform data** and select the `Fact_Orders` query.
3. Edit its source step to use the repository's `Sample - Superstore.csv` file, or set up a suitable parameterized path for your environment.
4. Apply the changes and refresh the model.

The current path is documented here rather than changed in the Power BI project files.

## Validate report definitions

Run the repository's standard-library-only project check from the project root:

```powershell
python tools/validate_project.py
```

It parses the PBIP, report, and semantic-model JSON, checks the report-page structure and bundled CSV header, and runs on pushes and pull requests through `.github/workflows/validate-project.yml`. This check does not open Power BI Desktop or refresh the dataset.

## Publish changes

For a Power BI Service deployment, open the report in Power BI Desktop and use **Publish**. Confirm that the dataset credentials and source are configured for the target workspace. A publish-to-web URL is public; use it only when the report and its data are intended for public access.

The live report linked from this repository is already published separately. It may not reflect the exact revision of the PBIX/PBIP files in this repository.
