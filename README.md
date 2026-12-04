# Banking Data Analysis Project

A Python and SQL analysis project based on the supplied banking-clients CSV dataset. It creates cleaned data, summary metrics, grouped analysis reports, charts, and SQLite query outputs.

## Dataset
- 3,000 records
- 25 columns
- Includes client demographics, fee and loyalty classifications, income, deposits, loans, account balances, and lending measures.
- The supplied CSV contained no missing values at the time it was inspected. The script still handles invalid date and numeric values safely.

## Tools
- Python
- Pandas
- SQLite / SQL
- Matplotlib
- GitHub Actions

## Run locally
```bash
pip install -r requirements.txt
python main.py
```

Place the source file at `data/banking-clients.csv`.

## Outputs
Generated files are saved in `outputs/`:
- `summary.json`
- `cleaned_banking_clients.csv`
- `nationality_analysis.csv`
- `loyalty_analysis.csv`
- `fee_structure_analysis.csv`
- SQL query result CSV files
- PNG charts
- `banking_analysis.db`

## Automation
GitHub Actions can run the analysis daily and can also be started manually from the Actions tab. The workflow commits updated files in `outputs/` to the repository.

## Note
Use only data you are authorized to publish. The dataset contains client names and identifiers; remove or anonymize personal information before making a repository public.
