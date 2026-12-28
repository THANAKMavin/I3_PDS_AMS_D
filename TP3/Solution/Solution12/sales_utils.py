from pathlib import Path
import pandas as pd

"""Step1. In sales_untils.py, write load_sales(), which reads a CSV file and adds revenue = quantity * unit pricep
    and total_by_product(), the revenue per product, best first.
"""

def load_sales(path):
    df = pd.read_csv(path)
    df["revenue"] = df["quantity"] * df["unit_price"]
    return df

def total_by_product(df):
    totals = df.groupby("product")["revenue"].sum()
    return totals.sort_values(ascending = False)

"""Step2. Still in sales_utils.py add best_seller() and a self-test. The self-test runs when run sales_utils.py itself,
    but not when you import it.
"""

def best_seller(df):
    return total_by_product(df).idxmax()

if __name__ == "__main__":
    demo = load_sales(Path(__file__).parent / "sales.csv")
    print("Self-test, best seller:", best_seller(demo))