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

The bundled [`Sample - Superstore.csv`](../Sample%20-%20Superstore.csv) is from the [Superstore Dataset - Final on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final). It contains 21 columns:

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

These measures evaluate in the current report filter context. For their DAX definitions, formatting, and display folders, see [`_Measures.tmdl`](../Mini_Demo.SemanticModel/definition/tables/_Measures.tmdl).
