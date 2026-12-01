# Data model

The semantic model follows a star-schema approach: the order-line table carries the numeric business events, and the dimensions provide descriptive fields for filtering and grouping.

## Model layout

```mermaid
flowchart LR
    Date[Dim_Date] -->|Order Date - active| Orders[Fact_Orders]
    Product[Dim_Product] -->|ProductKey| Orders
    Customer[Dim_Customer] -->|CustomerKey| Orders
    Geography[Dim_Geography] -->|GeographyKey| Orders
    Date -.->|Ship Date - inactive| Orders
    Measures[_Measures] -.->|Measures| Orders
```

The active date relationship is based on `Order Date`. A second, inactive relationship connects `Ship Date` to the date dimension for measures that explicitly activate it.

## Tables

| Table | Role | Example fields |
|---|---|---|
| `Fact_Orders` | Order-line facts and measures' base columns | Order ID, Order Date, Ship Date, Sales, Quantity, Discount, Profit |
| `Dim_Date` | Calendar attributes for time-based analysis | Date, Year, Quarter, Month Name, Year-Month |
| `Dim_Product` | Product and merchandise grouping | Product ID, Product Name, Category, Sub-Category |
| `Dim_Customer` | Customer and segment grouping | Customer ID, Customer Name, Segment |
| `Dim_Geography` | Geographic grouping | Country, Region, State, City, Postal Code |
| `_Measures` | Explicit business and presentation measures | Total Sales, Total Profit, Profit Margin %, Sales YoY % |
| `Last_Refresh` | Refresh metadata | LastRefresh |
| `Metric Switch` | Field-parameter support for metric selection | Metric Switch |

The dimension tables are derived from distinct values in the order facts. Product and geography keys are composed from multiple source attributes where needed.

## Source data fields

The bundled CSV contains one row per order line and is sourced from the [Superstore Dataset - Final on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final). Check the dataset page for attribution and reuse terms. Its fields include:

| Group | Fields |
|---|---|
| Order | `Row ID`, `Order ID`, `Order Date`, `Ship Date`, `Ship Mode` |
| Customer | `Customer ID`, `Customer Name`, `Segment` |
| Geography | `Country`, `City`, `State`, `Postal Code`, `Region` |
| Product | `Product ID`, `Category`, `Sub-Category`, `Product Name` |
| Performance | `Sales`, `Quantity`, `Discount`, `Profit` |

## Measure families

- **Sales and volume:** Total Sales, Orders, Total Quantity, Average Order Value, and Top 10 Products by Sales.
- **Profitability:** Total Profit, Profit Margin %, Loss-Making Orders, and Loss-Making Order Rate %.
- **Time intelligence:** Sales YTD, Sales PY, Sales YoY %, Sales MoM %, and other year-over-year comparisons.
- **Customer analysis:** Customers, New Customers, Returning Customers, and Orders per Customer.
- **Discount and fulfillment:** Average Discount %, Discounted Sales Share %, and Average Days to Ship.

Measures respond to the report's filter context. Refer to `Mini_Demo.SemanticModel/definition/tables/_Measures.tmdl` for the formulas and formatting.
