# Data model

The `Mini_Demo.SemanticModel` definition uses an order-line fact table and descriptive dimensions to support the report's sales, customer, product, geography, date, and shipping analyses.

## Relationship layout

```mermaid
flowchart LR
    Date["Dim_Date"] -->|"OrdersToDate · Order Date"| Fact["Fact_Orders"]
    Date -.->|"FactToDateShipDate · inactive Ship Date"| Fact
    Product["Dim_Product"] -->|"OrdersToProduct · ProductKey"| Fact
    Customer["Dim_Customer"] -->|"OrdersToCustomer · CustomerKey"| Fact
    Geography["Dim_Geography"] -->|"OrdersToGeography · GeographyKey"| Fact
    Measures["_Measures · measures"] -.-> Fact
```

The active date relationship filters orders by `Order Date`. The separate `Ship Date` relationship is inactive, so a measure that needs shipping-date analysis must explicitly activate that relationship in DAX.

## Tables and roles

| Table | Role | Representative columns |
|---|---|---|
| `Fact_Orders` | Transaction-line data and numeric values | Order ID, Order Date, Ship Date, Ship Mode, Sales, Quantity, Discount, Profit |
| `Dim_Date` | Calendar and time-intelligence attributes | Date, Year, Quarter, Month Name, Year-Month |
| `Dim_Product` | Product description and merchandise hierarchy | Product ID, Product Name, Category, Sub-Category |
| `Dim_Customer` | Customer identity and segment | Customer ID, Customer Name, Segment |
| `Dim_Geography` | Geographic drill-down | Country, Region, State, City, Postal Code |
| `_Measures` | Explicit business measures and report calculations | Total Sales, Total Profit, Profit Margin %, Sales YoY % |
| `Last_Refresh` | Refresh timestamp metadata | LastRefresh |
| `Metric Switch` | Field-parameter selection for switching metrics | Metric Switch |

The product and geography dimensions are calculated from distinct fact-table values. Their keys preserve the source attributes used to define each unique product or location.

## Source data

The bundled [`data/Sample - Superstore.csv`](../data/Sample%20-%20Superstore.csv) is from the [Superstore Dataset - Final on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final). It contains 21 columns:

| Group | Fields |
|---|---|
| Order | `Row ID`, `Order ID`, `Order Date`, `Ship Date`, `Ship Mode` |
| Customer | `Customer ID`, `Customer Name`, `Segment` |
| Geography | `Country`, `City`, `State`, `Postal Code`, `Region` |
| Product | `Product ID`, `Category`, `Sub-Category`, `Product Name` |
| Measures | `Sales`, `Quantity`, `Discount`, `Profit` |

Power Query imports the CSV into `Fact_Orders`. The current M source uses Windows-1252 encoding and an absolute path from the original authoring machine. See the [project guide](project-guide.md#data-source-and-portability) before refreshing on another computer.

## DAX measure families

The `_Measures` table groups the report's calculations into several analytical themes:

- **Sales and orders:** `Total Sales`, `Orders`, `Total Quantity`, `Avg Order Value`, `Top 10 Products by Sales`.
- **Profit and discount:** `Total Profit`, `Profit Margin %`, `Avg Discount %`, `Loss-Making Orders`, `Discounted Sales Share %`.
- **Time intelligence:** `Sales YTD`, `Sales PY`, `Sales YoY %`, `Sales MoM %`, `Profit YoY %`, and moving averages.
- **Customers:** `Customers`, `New Customers`, `Returning Customers`, `Orders per Customer`.
- **Shipping:** `Avg Days to Ship`.
- **Report presentation:** HTML-based KPI, banner, card, and headline measures used by custom visuals.

These measures evaluate in the current report filter context. For their DAX definitions, formatting, and display folders, see [`_Measures.tmdl`](../report/Mini_Demo.SemanticModel/definition/tables/_Measures.tmdl).

## Data lifecycle

```mermaid
flowchart LR
    Source["Source dataset<br/>Kaggle CSV"] --> Extract["Extract<br/>Power Query"]
    Extract --> Raw["Load<br/>Fact_Orders"]
    Raw --> Conform["Conform<br/>Calculated dimensions"]
    Conform --> Model["Semantic model<br/>Relationships + DAX"]
    Model --> Visualize["Report visuals<br/>Desktop + Service"]
    Visualize --> Publish["Publish<br/>Power BI workspace"]
    Publish --> Observe["Review + refresh<br/>KPI validation"]
    Observe -.->|new CSV or schema change| Source
```

| Stage | Owner artifact | Lifecycle responsibility |
|---|---|---|
| **Source** | [`data/Sample - Superstore.csv`](../data/Sample%20-%20Superstore.csv) | Preserve the original 21-column dataset and document schema or provenance changes. |
| **Extract** | `Fact_Orders` Power Query | Repoint the local file source, set encoding, promote headers, and refresh. |
| **Transform** | `Fact_Orders` and calculated dimensions | Define fact grain, derived keys, date attributes, and descriptive dimensions consistently. |
| **Model** | [`report/Mini_Demo.SemanticModel/`](../report/Mini_Demo.SemanticModel/) | Maintain relationships, cardinality, filter directions, DAX measures, and refresh metadata. |
| **Consume** | [`report/Mini_Demo.Report/`](../report/Mini_Demo.Report/) | Bind visuals to approved fields and measures; validate filter and bookmark behavior. |
| **Publish** | [`report/Mini_Demo.pbix`](../report/Mini_Demo.pbix) | Package the tested report and publish with workspace credentials configured. |

### Refresh lifecycle

1. Open `Mini_Demo.pbip` or `Mini_Demo.pbix` in Power BI Desktop.
2. Repoint `Fact_Orders` to a local copy of the CSV if the absolute source path is invalid.
3. Apply the query, refresh the semantic model, and confirm that row counts and key relationships remain valid.
4. Check `Last_Refresh`, sales/profit totals, date coverage, and representative category/region values.
5. Reopen the report and test slicers, drill-through, tooltips, bookmarks, and custom visuals.
6. Publish only after Desktop validation; configure credentials and scheduled refresh in the target workspace.

> [!IMPORTANT]
> Automated repository validation checks structure, JSON, page definitions, and the CSV header. It does **not** refresh data, execute DAX, or validate rendered visuals.

## Lineage and dependencies

```mermaid
flowchart TD
    CSV["data/Sample - Superstore.csv"] --> PQ["Power Query M<br/>Fact_Orders"]
    PQ --> FO["Fact_Orders<br/>order-line grain"]
    FO --> DD["Dim_Date"]
    FO --> DP["Dim_Product"]
    FO --> DC["Dim_Customer"]
    FO --> DG["Dim_Geography"]
    FO --> RM["_Measures"]
    DD -->|Order Date active| FO
    DD -.->|Ship Date inactive| FO
    DP --> FO
    DC --> FO
    DG --> FO
    RM --> VIS["Executive Overview + Profit Drivers"]
    FO --> VIS
```

- **Fact grain:** one row per Superstore order line, using `Order ID`, product, customer, geography, dates, and order-line measures.
- **Dimension grain:** `Dim_Date` contains calendar rows; product, customer, and geography dimensions are derived from distinct source values.
- **Filter path:** dimensions filter `Fact_Orders` through one-to-many relationships.
- **Active date:** `Order Date` drives normal time intelligence and report filtering.
- **Inactive date:** `Ship Date` is available only when DAX explicitly activates its relationship.
- **Measure dependency:** `_Measures` may combine fact measures, dimension attributes, field parameters, and inactive relationship logic.
- **Presentation dependency:** HTML and Deneb visuals consume TMDL measures or projected semantic-model fields through their report visual bindings.

## Modeling standards

- Keep facts numeric and additive in `Fact_Orders`; keep descriptive attributes in dimensions.
- Use surrogate keys or stable source identifiers for each dimension relationship.
- Prefer one active relationship per date/dimension role unless a documented DAX pattern requires otherwise.
- Centralize reusable calculations in `_Measures`; avoid duplicating equivalent DAX in report visuals.
- Preserve explicit filters, sort fields, and display folders when adding measures or calculated columns.
- Do not introduce many-to-many relationships or bidirectional filtering without a documented business reason.
- Test total, subtotal, page filter, slicer, and cross-filter behavior after any model or relationship change.

## Change impact checklist

| Change | Validate |
|---|---|
| CSV columns or source path | Power Query schema, encoding, 21 expected headers, local refresh, and source documentation. |
| Fact or dimension table | Row grain, key uniqueness, relationships, totals, and existing measures. |
| Relationship or date role | Filter direction, active/inactive behavior, time-intelligence measures, and cross-filter effects. |
| DAX measure | Desktop values, format, subtotals, filter context, and HTML/Deneb consumers. |
| Visual binding | Field names, tooltips, tab order, filters, bookmarks, and 4K rendering. |
| Semantic model or PBIP | TMDL JSON structure and `python tools/validate_project.py`. |
