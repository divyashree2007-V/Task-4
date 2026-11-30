
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("analysed_retail_sales.csv")

df.columns = df.columns.str.strip().str.lower().str.replace("_", " ")

def find_column(names):
    for name in names:
        for col in df.columns:
            if col == name or name in col:
                return col
    return None

amount_col = find_column([
    "total amount", "total sales", "sales",
    "revenue", "amount"
])

category_col = find_column([
    "product category", "category", "product"
])

gender_col = find_column(["gender", "sex"])
age_col = find_column(["age"])

sns.set_theme(style="whitegrid")

# 1. Sales by category
if category_col:
    plt.figure(figsize=(9, 5))
    if amount_col:
        sales = df.groupby(category_col)[amount_col].sum()
        sales.plot(kind="bar")
        plt.ylabel("Total Sales")
    else:
        df[category_col].value_counts().plot(kind="bar")
        plt.ylabel("Number of Records")

    plt.title("Sales by Product Category")
    plt.xlabel("Category")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("category_sales.png")
    plt.show()

# 2. Gender distribution
if gender_col:
    plt.figure(figsize=(7, 7))
    df[gender_col].value_counts().plot(
        kind="pie", autopct="%1.1f%%"
    )
    plt.title("Customer Gender Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("gender_distribution.png")
    plt.show()

# 3. Sales distribution
if amount_col:
    plt.figure(figsize=(9, 5))
    sns.histplot(df[amount_col].dropna(), bins=20, kde=True)
    plt.title("Sales Distribution")
    plt.xlabel("Sales Amount")
    plt.tight_layout()
    plt.savefig("sales_distribution.png")
    plt.show()

# 4. Customer age distribution
if age_col:
    plt.figure(figsize=(9, 5))
    sns.histplot(df[age_col].dropna(), bins=15, kde=True)
    plt.title("Customer Age Distribution")
    plt.xlabel("Customer Age")
    plt.tight_layout()
    plt.savefig("age_distribution.png")
    plt.show()

print("All available visualizations created successfully!")
