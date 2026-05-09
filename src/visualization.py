import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os


def create_charts(df):
    print("\nCreating Charts...\n")
    os.makedirs("charts/matplotlib", exist_ok=True)
    os.makedirs("charts/seaborn", exist_ok=True)
    os.makedirs("charts/plotly", exist_ok=True)

    # -------------------------------
    # Matplotlib - Category Sales
    # -------------------------------
    category_sales = df.groupby("category")["sales"].sum()

    plt.figure(figsize=(6, 4))
    category_sales.plot(kind="bar")

    plt.title("Category Wise Sales")
    plt.xlabel("Category")
    plt.ylabel("Sales")

    plt.tight_layout()

    plt.savefig("charts/matplotlib/category_sales.png")

    print("Matplotlib chart created")

    # -------------------------------
    # Seaborn - Profit Distribution
    # -------------------------------
    plt.figure(figsize=(6, 4))

    sns.histplot(df["profit"], kde=True)

    plt.title("Profit Distribution")

    plt.tight_layout()

    plt.savefig("charts/seaborn/profit_distribution.png")

    print("Seaborn chart created")

    # -------------------------------
    # Plotly - City Wise Sales
    # -------------------------------
    city_sales = (
        df.groupby("city")["sales"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        city_sales,
        x="city",
        y="sales",
        title="City Wise Sales"
    )

    fig.write_html("charts/plotly/city_sales.html")

    print("Plotly chart created")