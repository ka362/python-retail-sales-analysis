from data_loader import load_data
from analysis import analyze_data
from visualization import create_charts
from data_cleaning import clean_data

def main():
    file_path = "data/retail_sales.csv"

    df = load_data(file_path)


    if df is not None:
        print("\nData Loaded Successfully into DataFrame")

    cleaned_df = clean_data(df)

    cleaned_df.to_csv("cleaned_data/cleaned_retail_sales.csv", index=False)

    analyze_data(cleaned_df)

    create_charts(cleaned_df)

    print("\nProject completed successfully")


if __name__ == "__main__":
    main()