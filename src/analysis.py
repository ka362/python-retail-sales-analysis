def analyze_data(df):
    print("\nStarting Data Analysis...\n")

    # Total sales
    total_sales = df["sales"].sum()
    print("Total Sales:", total_sales)

    # Total profit
    total_profit = df["profit"].sum()
    print("Total Profit:", total_profit)

    # Average sales
    average_sales = df["sales"].mean()
    print("Average Sales:", average_sales)

    # Top 5 products by sales
    top_products = (
        df.groupby("product")["sales"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    print("\nTop 5 Products:")
    print(top_products)

    # City-wise sales
    city_sales = (
        df.groupby("city")["sales"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\nCity-wise Sales:")
    print(city_sales)

    # Category-wise profit
    category_profit = (
        df.groupby("category")["profit"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\nCategory-wise Profit:")
    print(category_profit)