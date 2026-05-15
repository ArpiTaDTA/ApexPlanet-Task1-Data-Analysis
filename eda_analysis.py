from pathlib import Path
import sqlite3

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent
DATA_PATH = ROOT_DIR / "task1" / "cleaned_dataset.csv"
FIGURES_DIR = BASE_DIR / "figures"
REPORTS_DIR = BASE_DIR / "reports"
SQL_FILE = BASE_DIR / "business_questions.sql"
EDA_REPORT = REPORTS_DIR / "eda_report.md"
DASHBOARD_MOCKUP = REPORTS_DIR / "static_dashboard_mockup.md"


BUSINESS_QUERIES = {
    "top_customers_by_purchase": """
        SELECT Customer_ID, Name, Purchase_Amount
        FROM customers
        ORDER BY Purchase_Amount DESC
        LIMIT 5;
    """,
    "average_purchase_by_gender": """
        SELECT Gender,
               ROUND(AVG(Purchase_Amount), 2) AS Avg_Purchase,
               COUNT(*) AS Customer_Count
        FROM customers
        GROUP BY Gender
        ORDER BY Avg_Purchase DESC;
    """,
    "salary_band_performance": """
        SELECT
            CASE
                WHEN Salary < 45000 THEN 'Low'
                WHEN Salary < 60000 THEN 'Medium'
                ELSE 'High'
            END AS Salary_Band,
            COUNT(*) AS Customers,
            ROUND(AVG(Purchase_Amount), 2) AS Avg_Purchase
        FROM customers
        GROUP BY Salary_Band
        ORDER BY Avg_Purchase DESC;
    """,
    "join_year_trend": """
        SELECT SUBSTR(Join_Date, 1, 4) AS Join_Year,
               COUNT(*) AS Customers_Joined,
               ROUND(AVG(Purchase_Amount), 2) AS Avg_Purchase
        FROM customers
        GROUP BY Join_Year
        ORDER BY Join_Year;
    """,
    "tenure_purchase_relationship": """
        SELECT
            CASE
                WHEN Tenure_Days < 1300 THEN 'Recent'
                WHEN Tenure_Days < 1800 THEN 'Established'
                ELSE 'Long-term'
            END AS Tenure_Segment,
            COUNT(*) AS Customers,
            ROUND(AVG(Purchase_Amount), 2) AS Avg_Purchase
        FROM customers
        GROUP BY Tenure_Segment
        ORDER BY Avg_Purchase DESC;
    """,
}


def markdown_table(df: pd.DataFrame, include_index: bool = False) -> str:
    table = df.reset_index() if include_index else df.copy()
    table = table.fillna("")
    headers = [str(column) for column in table.columns]
    rows = [[str(value) for value in row] for row in table.to_numpy()]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(lines)


def save_figures(df: pd.DataFrame) -> None:
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(8, 5))
    sns.histplot(df["Purchase_Amount"], bins=6, kde=True, color="#2F80ED")
    plt.title("Purchase Amount Distribution")
    plt.xlabel("Purchase Amount")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "purchase_distribution.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.barplot(
        data=df,
        x="Gender",
        y="Purchase_Amount",
        hue="Gender",
        estimator="mean",
        errorbar=None,
        palette="Set2",
        legend=False,
    )
    plt.title("Average Purchase by Gender")
    plt.xlabel("Gender")
    plt.ylabel("Average Purchase")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "avg_purchase_by_gender.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="Salary", y="Purchase_Amount", hue="Gender", s=90)
    plt.title("Salary vs Purchase Amount")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "salary_vs_purchase.png", dpi=160)
    plt.close()

    corr = df[["Age", "Salary", "Purchase_Amount", "Tenure_Days", "Purchase_to_Salary_Ratio"]].corr()
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap="vlag", center=0, fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "correlation_heatmap.png", dpi=160)
    plt.close()


def run_sql_queries(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    with sqlite3.connect(":memory:") as conn:
        df.to_sql("customers", conn, index=False, if_exists="replace")
        return {
            name: pd.read_sql_query(query, conn)
            for name, query in BUSINESS_QUERIES.items()
        }


def write_sql_file() -> None:
    lines = ["-- Task 2 business questions and SQL queries", ""]
    for name, query in BUSINESS_QUERIES.items():
        lines.append(f"-- {name.replace('_', ' ').title()}")
        lines.append(query.strip())
        lines.append("")
    SQL_FILE.write_text("\n".join(lines), encoding="utf-8")


def write_eda_report(df: pd.DataFrame, results: dict[str, pd.DataFrame]) -> None:
    numeric_summary = markdown_table(df.describe(include="number").round(2), include_index=True)
    categorical_summary = markdown_table(df[["Gender"]].value_counts().reset_index(name="Count"))
    corr_purchase_salary = df["Salary"].corr(df["Purchase_Amount"])

    lines = [
        "# Task 2 EDA Report",
        "",
        "## Descriptive Statistics",
        numeric_summary,
        "",
        "## Categorical Summary",
        categorical_summary,
        "",
        "## Key Visualizations",
        "- `figures/purchase_distribution.png`: Shows most purchases are clustered around the middle of the sample range.",
        "- `figures/avg_purchase_by_gender.png`: Compares average purchase value by gender.",
        "- `figures/salary_vs_purchase.png`: Shows the relationship between salary and purchase amount.",
        "- `figures/correlation_heatmap.png`: Summarizes relationships among numeric fields.",
        "",
        "## SQL Business Question Results",
    ]
    for name, table in results.items():
        lines.extend(["", f"### {name.replace('_', ' ').title()}", markdown_table(table)])

    lines.extend(
        [
            "",
            "## Insights",
            f"- Salary and purchase amount have a correlation of `{corr_purchase_salary:.2f}`, indicating a strong positive relationship in this small sample.",
            "- Higher salary-band customers show stronger average purchase value.",
            "- Customer tenure can be used with purchase value to prioritize retention and upsell outreach.",
        ]
    )
    EDA_REPORT.write_text("\n".join(lines), encoding="utf-8")


def write_dashboard_mockup(df: pd.DataFrame) -> None:
    total_purchase = df["Purchase_Amount"].sum()
    avg_purchase = df["Purchase_Amount"].mean()
    avg_salary = df["Salary"].mean()
    top_customer = df.sort_values("Purchase_Amount", ascending=False).iloc[0]

    content = f"""# Static Dashboard Mock-up

## KPI Tiles

| KPI | Value | Why It Matters |
| --- | ---: | --- |
| Total Purchase Value | {total_purchase:,.2f} | Measures total customer revenue in the sample. |
| Average Purchase Value | {avg_purchase:,.2f} | Tracks typical customer spend. |
| Average Salary | {avg_salary:,.2f} | Helps compare spending power against purchase behavior. |
| Top Customer | {top_customer['Name']} | Highlights the strongest customer in the sample. |

## Recommended Dashboard Layout

1. Top row: KPI tiles for total purchase, average purchase, average salary, and customer count.
2. Left panel: purchase amount distribution.
3. Middle panel: salary vs purchase scatter plot.
4. Right panel: average purchase by gender.
5. Bottom panel: correlation heatmap and SQL insight table.

## Visual Assets

- `../figures/purchase_distribution.png`
- `../figures/avg_purchase_by_gender.png`
- `../figures/salary_vs_purchase.png`
- `../figures/correlation_heatmap.png`
"""
    DASHBOARD_MOCKUP.write_text(content, encoding="utf-8")


def main() -> None:
    FIGURES_DIR.mkdir(exist_ok=True)
    REPORTS_DIR.mkdir(exist_ok=True)

    df = pd.read_csv(DATA_PATH)
    save_figures(df)
    results = run_sql_queries(df)
    write_sql_file()
    write_eda_report(df, results)
    write_dashboard_mockup(df)
    print(f"Saved EDA report to {EDA_REPORT}")
    print(f"Saved SQL queries to {SQL_FILE}")
    print(f"Saved dashboard mockup to {DASHBOARD_MOCKUP}")


if __name__ == "__main__":
    main()
