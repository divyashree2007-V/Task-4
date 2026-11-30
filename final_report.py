
import pandas as pd

df = pd.read_csv("analysed_retail_sales.csv")

df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace("_", " ")
)

def find_column(names):
    for name in names:
        for col in df.columns:
            if col == name or name in col:
                return col
    return None

amount = find_column([
    "total amount", "total sales", "sales",
    "revenue", "amount"
])

category = find_column([
    "product category", "category", "product"
])

gender = find_column(["gender", "sex"])
age = find_column(["age"])

report = []

report.append("RETAIL SALES DATA ANALYSIS REPORT")
report.append("=" * 45)

report.append("\n1. PROJECT OVERVIEW")
report.append(
    "This project analyses retail sales data to understand "
    "sales performance and customer purchasing patterns."
)

report.append("\n2. DATASET INFORMATION")
report.append(f"Total Records: {len(df)}")
report.append(f"Total Columns: {len(df.columns)}")

report.append("\n3. KEY FINDINGS")

if amount:
    df[amount] = pd.to_numeric(df[amount], errors="coerce")
    report.append(f"Total Revenue: {df[amount].sum():.2f}")
    report.append(f"Average Sales: {df[amount].mean():.2f}")

if category:
    if amount:
        category_sales = df.groupby(category)[amount].sum()
        report.append(
            f"Best Performing Category: {category_sales.idxmax()}"
        )
    else:
        report.append(
            f"Most Common Category: {df[category].mode()[0]}"
        )

if gender:
    report.append(
        f"Most Frequent Customer Gender: {df[gender].mode()[0]}"
    )

if age:
    df[age] = pd.to_numeric(df[age], errors="coerce")
    if df[age].notna().any():
        report.append(
            f"Average Customer Age: {df[age].mean():.2f}"
        )
    else:
        report.append("Customer age data is unavailable.")

report.append("\n4. CONCLUSION")
report.append(
    "The analysis provides useful insights into retail sales "
    "performance, customer behaviour and product categories. "
    "The visualizations help identify patterns and support "
    "better business decisions."
)

report.append("\n5. TOOLS USED")
report.append("Python, Pandas, Matplotlib and Seaborn")

with open(
    "Retail_Sales_Final_Report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write("\n".join(report))

print("\n".join(report))
print("\nFinal report generated successfully!")
