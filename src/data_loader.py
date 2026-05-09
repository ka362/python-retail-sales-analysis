import pandas as pd


def load_data(file_path):
    try:
        df = pd.read_csv(file_path)

        print("\nDataset Loaded Successfully\n")

        print("First 5 Rows:")
        print(df.head())

        print("\nDataset Shape:")
        print(df.shape)

        print("\nColumn Names:")
        print(df.columns)

        return df

    except Exception as error:
        print(f"Error while loading dataset: {error}")
        return None