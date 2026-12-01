<p align="center">
  <img src="report/Mini_Demo.Report/StaticResources/RegisteredResources/logo.svg" alt="Superstore Insights icon: SS monogram with rising sales bars" width="72" height="72">
</p>

<div align="center">

# Superstore Insights

### `Mini_Demo` · a 4K Power BI report for retail performance and profit drivers

[![Power BI report](https://img.shields.io/badge/Power%20BI-Open%20live%20report-F2C811?logo=powerbi&logoColor=111827)](https://app.powerbi.com/view?r=eyJrIjoiMGM4MzYxZTktNjdmYS00MDM1LWIwZjItYzUzOGYxNjhjZDQ2IiwidCI6IjJiYjZlNWJjLWMxMDktNDdmYi05NDMzLWMxYzZmNGZhMzNmZiIsImMiOjl9)
[![Validation](https://github.com/Sohila-Khaled-Abbas/Superstore-Dashboard/actions/workflows/validate-project.yml/badge.svg)](https://github.com/Sohila-Khaled-Abbas/Superstore-Dashboard/actions/workflows/validate-project.yml)
[![PBIP + PBIX](https://img.shields.io/badge/Power%20BI-PBIP%20%2B%20PBIX-0F766E)](#project-contents)

**[Open the published interactive dashboard ↗](https://app.powerbi.com/view?r=eyJrIjoiMGM4MzYxZTktNjdmYS00MDM1LWIwZjItYzUzOGYxNjhjZDQ2IiwidCI6IjJiYjZlNWJjLWMxMDktNDdmYi05NDMzLWMxYzZmNGZhMzNmZiIsImMiOjl9)**

*Explore the report pages, inspect the semantic model, or open the packaged `.pbix` in Power BI Desktop.*

</div>

---

## Project snapshot

| | |
|---|---|
| **Repository** | `Superstore-Dashboard` |
| **In-report brand** | `Superstore Insights` |
| **Purpose** | Analyze the Sample Superstore retail orders dataset |
| **Report** | `Mini_Demo` — Home, Executive Overview, and Profit Drivers |
| **Canvas** | 3 report pages designed at **3840 × 2160** |
| **Model** | `Fact_Orders` with date, product, customer, and geography dimensions |
| **Authoring** | Power BI Desktop, DAX, Power Query (M), TMDL |
| **Dataset** | [Superstore Dataset - Final on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) |
| **Live report** | [Open in Power BI](https://app.powerbi.com/view?r=eyJrIjoiMGM4MzYxZTktNjdmYS00MDM1LWIwZjItYzUzOGYxNjhjZDQ2IiwidCI6IjJiYjZlNWJjLWMxMDktNDdmYi05NDMzLWMxYzZmNGZhMzNmZiIsImMiOjl9) |

## Current dashboard experience

| Page | What it shows |
|:---|:---|
| **Home** | Headline sales, profit, margin, order, and customer metrics; dataset coverage and model metadata; links to the analysis pages. |
| **Executive Overview** | Sales, profit, margin, and distinct-order KPIs; a monthly trend with Sales, Profit, and Orders views; top products, category mix, leading states, and customer segments. |
| **Profit Drivers** | Profit, margin, discount, and loss-making-order KPIs; sub-category profitability, discount-margin analysis, top profit engines and drags, and a prescriptive playbook. |

The analysis pages provide a filter drawer for year, region, segment, and category, plus reset and cross-filter interactions. The screenshots below are static references; live values change with report filters and refreshes.

<details>
<summary><strong>Screenshots and recording</strong></summary>

The repository includes original dashboard captures and a walkthrough video:

| Home | Executive Overview | Profit Drivers |
|:---:|:---:|:---:|
| [Open screenshot](images/Home-Page.png) | [Open screenshot](images/Executive-Overview.png) | [Open screenshot](images/Profit-Drivers.png) |

[Open the dashboard recording](video/Live-Dashboard.mp4).

See [Media, screenshots & previews](docs/media-and-preview.md) for asset details and usage guidance.

</details>

## The report

| Page | What it is for |
|:---|:---|
| **Home** | A designed landing page that introduces the report and guides users into the analysis. |
| **Executive Overview** | A high-level view of sales, year-over-year movement, regional demand, and customer-segment trends. |
| **Profit Drivers** | A closer look at sub-category profitability, discount impact, and order-to-shipment performance. |

Interactive filters include fiscal year, region, customer segment, and product category. The report uses HTML Content and Deneb custom visuals alongside native Power BI visuals, slicers, bookmarks, and navigation buttons.

<details>
<summary><strong>Design details</strong></summary>

- 4K page layouts sized at 3840 × 2160.
- A warm neutral canvas (`#F7F5F0`) with teal (`#0F766E`) and copper (`#C2410C`) accents.
- A custom Power BI theme, reusable SVG icons, and static/animated background resources.
- A landing-page design is also available at [`html/home-page.html`](html/home-page.html).

</details>

## Project process

Follow the data from source to published report. The editable PBIP project and its documentation are versioned on GitHub, where each change runs through structural validation.

```mermaid
flowchart LR
    subgraph S["01 · SOURCE"]
        CSV["Kaggle dataset<br/>data/Sample - Superstore.csv"]
        PQ["Power Query (M)<br/>21 source columns"]
    end

    subgraph M["02 · MODEL"]
        Fact["Fact_Orders<br/>Order-line facts"]
        Dims["Calculated dimensions<br/>Date · Product · Customer · Geography"]
        Measures["_Measures<br/>DAX calculations"]
        Model["Semantic model"]
    end

    subgraph R["03 · REPORT"]
        PBIP["report/Mini_Demo.pbip<br/>Editable project"]
        Pages["4K report pages<br/>Home · Executive Overview · Profit Drivers"]
        PBIX["report/Mini_Demo.pbix<br/>Packaged report"]
    end

    subgraph D["04 · SHARE"]
        GitHub["GitHub repository<br/>Source · data · docs"]
        CI["GitHub Actions<br/>Project validation"]
        Service["Power BI Service<br/>Published dashboard"]
    end

    CSV --> PQ --> Fact
    Fact --> Dims
    Fact --> Model
    Dims --> Model
    Measures --> Model
    Model --> PBIP
    PBIP --> Pages --> PBIX --> Service
    PBIP --> GitHub --> CI

    classDef source fill:#fff7ed,stroke:#c2410c,color:#7c2d12,stroke-width:2px;
    classDef model fill:#ecfeff,stroke:#0f766e,color:#134e4a,stroke-width:2px;
    classDef report fill:#eff6ff,stroke:#2563eb,color:#1e3a8a,stroke-width:2px;
    classDef delivery fill:#f5f3ff,stroke:#7c3aed,color:#4c1d95,stroke-width:2px;
    class CSV,PQ source;
    class Fact,Dims,Measures,Model model;
    class PBIP,Pages,PBIX report;
    class GitHub,CI,Service delivery;
    style S fill:#fffaf5,stroke:#fed7aa,stroke-width:1px;
    style M fill:#f0fdfa,stroke:#99f6e4,stroke-width:1px;
    style R fill:#f8faff,stroke:#bfdbfe,stroke-width:1px;
    style D fill:#faf8ff,stroke:#ddd6fe,stroke-width:1px;
    linkStyle default stroke:#64748b,stroke-width:2px;
```

## Model at a glance

The semantic model separates order-line facts from reusable descriptive dimensions. `Order Date` is the active date relationship; `Ship Date` is available through a separate inactive relationship.

```mermaid
flowchart LR
    CSV["data/Sample - Superstore.csv"] --> M["Power Query (M)"]
    M --> F["Fact_Orders"]
    Date["Dim_Date"] -->|"Order Date · active"| F
    Date -.->|"Ship Date · inactive"| F
    Product["Dim_Product"] --> F
    Customer["Dim_Customer"] --> F
    Geo["Dim_Geography"] --> F
    Measures["_Measures · DAX"] --> Report["Report visuals"]
    F --> Report
```

The `_Measures` table includes sales and profit KPIs, order and customer counts, time comparisons, product ranking, discount analysis, and shipping metrics. See the [data-model guide](docs/data-model.md) for table details and measure examples.

For examples and editing guidance on the Deneb and HTML Content visuals, filter-panel bookmarks, and the dashboard's visual system, see [Visuals, bookmarks & design](docs/visuals-and-design.md).

## Get started

### View the packaged report

Open [`report/Mini_Demo.pbix`](report/Mini_Demo.pbix) in Power BI Desktop to explore the packaged report.

### Work with the editable project

1. Clone or download this repository.
2. Open [`report/Mini_Demo.pbip`](report/Mini_Demo.pbip) in Power BI Desktop.
3. If you need to refresh data, repoint the `Fact_Orders` query to the local [`data/Sample - Superstore.csv`](data/Sample%20-%20Superstore.csv) file.

> **Refresh note:** The current Power Query source contains the original author's absolute Windows path. The PBIP files are intentionally unchanged; instructions for reconnecting the CSV are in the [project guide](docs/project-guide.md#data-source-and-portability).

```powershell
git clone https://github.com/Sohila-Khaled-Abbas/Superstore-Dashboard.git
cd Superstore-Dashboard
```

## Project contents

| Path | Description |
|---|---|
| [`report/Mini_Demo.pbix`](report/Mini_Demo.pbix) | Packaged Power BI report |
| [`report/Mini_Demo.pbip`](report/Mini_Demo.pbip) | Power BI Project entry point |
| [`report/Mini_Demo.Report/`](report/Mini_Demo.Report/) | Page definitions, visuals, themes, and registered resources |
| [`report/Mini_Demo.SemanticModel/`](report/Mini_Demo.SemanticModel/) | TMDL tables, relationships, and DAX measures |
| [`data/`](data/) | Source datasets, including [`data/Sample - Superstore.csv`](data/Sample%20-%20Superstore.csv) |
| [`html/`](html/) | Standalone 4K design preview at [`html/home-page.html`](html/home-page.html) |
| [`images/`](images/) | Original dashboard screenshots |
| [`video/`](video/) | Dashboard recording |
| [`report/`](report/) | Reserved report output/export area |
| [`tools/`](tools/) | Project validation and report-generation scripts |
| [`.github/`](.github/) | Pull request template, issue forms, and project validation workflow |
| [`docs/`](docs/) | Project, data-model, lifecycle, visual, and design guides |

## Validate the repository

Run the standard-library-only structural check from the project root:

```powershell
python tools/validate_project.py
```

The check parses the PBIP and report/model JSON, verifies the three report pages, and checks the CSV header. GitHub Actions runs it on pushes and pull requests; it does not refresh the semantic model or replace checking visuals in Power BI Desktop.

## Further reading

| Guide | Covers |
|---|---|
| [Project guide](docs/project-guide.md) | Report pages, opening the PBIX/PBIP, refreshing data, and publishing |
| [Data model](docs/data-model.md) | Tables, relationships, data lifecycle, lineage, modeling standards, and DAX measure groups |
| [Dashboard landing page](docs/landing-page.md) | The Home-page design, static preview, and how it relates to the live Power BI page |
| [Visuals, bookmarks & design](docs/visuals-and-design.md) | Deneb, HTML Content, filter bookmarks, and visual design choices |
| [Media, screenshots & previews](docs/media-and-preview.md) | Dashboard captures, recording, standalone preview, and asset maintenance |
| [Contributing](CONTRIBUTING.md) | Validation and contribution workflow |

## Data provenance and reuse

The bundled CSV is sourced from the [Superstore Dataset - Final on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final). Check the dataset page for current attribution and reuse terms before redistributing the data. This repository does not currently include an open-source license.

---

<div align="center">

**Built for learning and hands-on retail analytics.**

</div>
