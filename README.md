<div align="center">

# Superstore Dashboard

### A Power BI walkthrough of retail sales, customers, products, and profit

[![Power BI](https://img.shields.io/badge/Power%20BI-Interactive%20report-F2C811?logo=powerbi&logoColor=111827)](https://app.powerbi.com/view?r=eyJrIjoiMGM4MzYxZTktNjdmYS00MDM1LWIwZjItYzUzOGYxNjhjZDQ2IiwidCI6IjJiYjZlNWJjLWMxMDktNDdmYi05NDMzLWMxYzZmNGZhMzNmZiIsImMiOjl9)
[![Validation](https://github.com/Sohila-Khaled-Abbas/Superstore-Dashboard/actions/workflows/validate-project.yml/badge.svg)](https://github.com/Sohila-Khaled-Abbas/Superstore-Dashboard/actions/workflows/validate-project.yml)
[![Power BI Project](https://img.shields.io/badge/Format-PBIP%20%2B%20PBIX-0F766E)](#project-files)

**[Open the live dashboard](https://app.powerbi.com/view?r=eyJrIjoiMGM4MzYxZTktNjdmYS00MDM1LWIwZjItYzUzOGYxNjhjZDQ2IiwidCI6IjJiYjZlNWJjLWMxMDktNDdmYi05NDMzLWMxYzZmNGZhMzNmZiIsImMiOjl9)**

</div>

---

## At a glance

| | |
|---|---|
| **Built with** | Power BI Desktop, DAX, Power Query |
| **Project formats** | Power BI Project (`.pbip`) and packaged report (`.pbix`) |
| **Dataset** | Sample Superstore order-line data |
| **Focus** | Sales performance, customers, product mix, geography, shipping, and profitability |
| **Live version** | [View on Power BI](https://app.powerbi.com/view?r=eyJrIjoiMGM4MzYxZTktNjdmYS00MDM1LWIwZjItYzUzOGYxNjhjZDQ2IiwidCI6IjJiYjZlNWJjLWMxMDktNDdmYi05NDMzLWMxYzZmNGZhMzNmZiIsImMiOjl9) |

## What you'll find

- **A multi-page analytical report** for exploring retail performance and its drivers.
- **A dimensional semantic model** with order facts and customer, product, geography, and date dimensions.
- **Reusable DAX measures** for sales, profit, margin, time comparisons, order value, and discount analysis.
- **A Power BI theme and report assets** for a consistent warm-neutral and teal visual style.
- **Validation tooling and project notes** to make the report easier to inspect and share.

## Explore the report

<div align="center">

| Start here | Investigate | Understand |
|:---:|:---:|:---:|
| **Sales & orders**<br>Follow performance over time | **Products & customers**<br>Compare mix and segments | **Profit & fulfillment**<br>Spot margin and shipping patterns |

[**Launch the interactive Power BI report ↗**](https://app.powerbi.com/view?r=eyJrIjoiMGM4MzYxZTktNjdmYS00MDM1LWIwZjItYzUzOGYxNjhjZDQ2IiwidCI6IjJiYjZlNWJjLWMxMDktNDdmYi05NDMzLWMxYzZmNGZhMzNmZiIsImMiOjl9)

</div>

> **Note:** GitHub does not render Power BI `<iframe>` embeds in README files. The link above opens the published report in Power BI. See the [project guide](docs/PROJECT_GUIDE.md#view-the-published-report) for an embeddable iframe snippet.

## Get started

### View or edit in Power BI Desktop

1. Clone or download this repository.
2. Open `Mini_Demo.pbix` for a packaged copy of the report, or open `Mini_Demo.pbip` to work with the project files.
3. If you use the PBIP project and need to refresh data, update its CSV source to the local `Sample - Superstore.csv` file in Power Query. The current source expression contains the original author's Windows path; details are in the [project guide](docs/PROJECT_GUIDE.md#data-source-and-portability).

### Clone the repository

```powershell
git clone https://github.com/Sohila-Khaled-Abbas/Superstore-Dashboard.git
cd Superstore-Dashboard
```

### Validate the project files

The repository check parses the PBIP and report/model JSON, verifies the report page structure, and checks the bundled CSV header.

```powershell
python tools/validate_project.py
```

The check uses only the Python standard library and runs automatically in GitHub Actions for pushes and pull requests.

## Project files

```text
.
├── Mini_Demo.pbip                  # Power BI Project entry point
├── Mini_Demo.pbix                  # Packaged Power BI report
├── Mini_Demo.Report/               # Report pages, visuals, themes, and assets
├── Mini_Demo.SemanticModel/         # TMDL model, dimensions, relationships, and measures
├── Sample - Superstore.csv         # Source data used by the model
├── home-page.html                  # Standalone 4K landing-page design
├── tools/                          # Report builders and validation script
├── docs/                           # Project and data-model documentation
└── .github/                        # Issue templates and automated validation
```

## Documentation

| Guide | What's inside |
|---|---|
| [Project guide](docs/PROJECT_GUIDE.md) | Open, refresh, publish, and troubleshoot the report |
| [Data model](docs/DATA_MODEL.md) | Tables, relationships, key fields, and measure families |
| [Contributing](CONTRIBUTING.md) | A small, practical contribution workflow |

## Data and reuse

`Sample - Superstore.csv` is sourced from the [Superstore Dataset - Final on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final). Review the dataset page's attribution and reuse terms before redistributing it or using it outside this learning project. **No open-source license is currently included for this repository**, so public visibility should not be interpreted as permission to reuse its contents.

---

<div align="center">

Made for learning, exploration, and better retail questions.

</div>
