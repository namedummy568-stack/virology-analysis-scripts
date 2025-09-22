import pandas as pd

def analyze_viral_data(filepath):
    df = pd.read_csv(filepath)
    print(df.head())
    print(df.describe())

if __name__ == "__main__":
    # Placeholder for actual data file
    # analyze_viral_data("viral_genomic_data_exp_A.csv")
    pass
