from pathlib import Path
import json
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "banking-clients.csv"
OUTPUT_DIR = ROOT / "outputs"
DB_FILE = OUTPUT_DIR / "banking_analysis.db"

def load_and_clean_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}. Put banking-clients.csv inside the data folder."
        )

    df = pd.read_csv(DATA_FILE)
    df.columns = df.columns.str.strip()
    df = df.drop_duplicates()

    # Convert the date column. The supplied file uses day-month-year dates.
    df["Joined Bank"] = pd.to_datetime(
        df["Joined Bank"], format="%d-%m-%Y", errors="coerce"
    )

    numeric_columns = [
        "Age", "Estimated Income", "Superannuation Savings",
        "Amount of Credit Cards", "Credit Card Balance", "Bank Loans",
        "Bank Deposits", "Checking Accounts", "Saving Accounts",
        "Foreign Currency Account", "Business Lending", "Properties Owned",
        "Risk Weighting"
    ]
    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df

def run_sql_analysis(df):
    OUTPUT_DIR.mkdir(exist_ok=True)
    with sqlite3.connect(DB_FILE) as conn:
        df.to_sql("banking_clients", conn, if_exists="replace", index=False)
        sql_text = (ROOT / "sql" / "analysis.sql").read_text(encoding="utf-8")
        # Execute each SELECT query and save its result as a CSV.
        queries = [q.strip() for q in sql_text.split(";") if q.strip()]
        for index, query in enumerate(queries, start=1):
            result = pd.read_sql_query(query, conn)
            result.to_csv(OUTPUT_DIR / f"sql_result_{index}.csv", index=False)

def create_analysis(df):
    metrics = {
        "total_clients": int(df["Client ID"].nunique()),
        "total_bank_loans": round(float(df["Bank Loans"].sum()), 2),
        "total_bank_deposits": round(float(df["Bank Deposits"].sum()), 2),
        "total_business_lending": round(float(df["Business Lending"].sum()), 2),
        "average_client_age": round(float(df["Age"].mean()), 2),
        "average_estimated_income": round(float(df["Estimated Income"].mean()), 2),
        "total_credit_card_balance": round(float(df["Credit Card Balance"].sum()), 2),
    }

    df.to_csv(OUTPUT_DIR / "cleaned_banking_clients.csv", index=False)

    nationality = (
        df.groupby("Nationality", dropna=False)
          .agg(Client_Count=("Client ID", "nunique"),
               Total_Deposits=("Bank Deposits", "sum"),
               Total_Loans=("Bank Loans", "sum"))
          .sort_values("Client_Count", ascending=False)
          .reset_index()
    )
    nationality.to_csv(OUTPUT_DIR / "nationality_analysis.csv", index=False)

    loyalty = (
        df.groupby("Loyalty Classification", dropna=False)
          .agg(Client_Count=("Client ID", "nunique"),
               Total_Deposits=("Bank Deposits", "sum"),
               Total_Loans=("Bank Loans", "sum"))
          .reset_index()
    )
    loyalty.to_csv(OUTPUT_DIR / "loyalty_analysis.csv", index=False)

    fee = (
        df.groupby("Fee Structure", dropna=False)
          .agg(Client_Count=("Client ID", "nunique"),
               Average_Income=("Estimated Income", "mean"))
          .reset_index()
    )
    fee.to_csv(OUTPUT_DIR / "fee_structure_analysis.csv", index=False)

    with open(OUTPUT_DIR / "summary.json", "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=4)

    # Save charts as image files for the portfolio.
    plt.figure(figsize=(9, 5))
    df.groupby("Nationality")["Bank Deposits"].sum().sort_values(ascending=False).plot(kind="bar")
    plt.title("Bank Deposits by Nationality")
    plt.xlabel("Nationality")
    plt.ylabel("Total Bank Deposits")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "deposits_by_nationality.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    df.groupby("Loyalty Classification")["Client ID"].nunique().sort_values(ascending=False).plot(kind="bar")
    plt.title("Clients by Loyalty Classification")
    plt.xlabel("Loyalty Classification")
    plt.ylabel("Number of Clients")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "clients_by_loyalty.png", dpi=150)
    plt.close()

    return metrics

def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    data = load_and_clean_data()
    metrics = create_analysis(data)
    run_sql_analysis(data)

    print("Banking data analysis completed successfully.")
    print(json.dumps(metrics, indent=4))
    print(f"Reports saved in: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
