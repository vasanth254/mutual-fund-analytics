
import pandas as pd
import os

folder = "data/raw"

for file in sorted(os.listdir(folder)):
    if file.endswith(".csv") and not file.startswith("live_nav_"):
        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        print("\n" + "=" * 50)
        print("FILE:", file)
        print("Shape:", df.shape)
        print("Duplicate rows:", df.duplicated().sum())

        print("\nMissing values:")
        print(df.isnull().sum())

        print("\nData types:")
        print(df.dtypes)
