# Mamaearth Returns & Growth Intelligence Pipeline

## Project Overview

An end-to-end data analytics pipeline that uses SQLite, Python/Pandas, and Gemini GenAI to analyze Mamaearth's revenue, returns, and business risks.

## Repository Structure

```text
Mamaearth-Returns-Growth-Intelligence/
│
├── README.md
│
├── sql/
│   ├── schema.sql
│   ├── seed_data.sql
│   └── reports.sql
│
├── data/
│   ├── customers.csv
│   ├── products.csv
│   └── orders.csv
│
├── analysis/
│   ├── clean_and_eda.py
│   └── visualize.py
│
├── visualizations/
│   ├── return_rate_by_payment.png
│   └── monthly_revenue_trend.png
│
└── narrator/
    ├── findings.json
    ├── generate_narrative.py
    └── sample_output.txt
```

## Execution Pipeline

### Step 1: SQL Relational Layer

Create and load the SQLite database in this order:

```bash
sqlite3 mamaearth.db < sql/schema.sql
sqlite3 mamaearth.db < sql/seed_data.sql
sqlite3 mamaearth.db < sql/reports.sql
```

The SQL layer creates relational tables, loads the raw CSV data, and generates business reports.

### Step 2: Python Data Analysis Layer

Run the analysis scripts in this order:

```bash
python analysis/clean_and_eda.py
python analysis/visualize.py
```

The first script loads the original CSV files, cleans the data, performs exploratory analysis, and calculates verified business findings.

Part 2 Task 5 writes the structured output to `narrator/findings.json`.

The visualization script generates:
- `visualizations/return_rate_by_payment.png`
- `visualizations/monthly_revenue_trend.png`

### Step 3: GenAI Narrative Layer

Install the Gemini client:

```bash
pip install google-genai
```

Configure the Gemini API key using the environment variable `NS_API_KEY`.

Linux/macOS:

```bash
export NS_API_KEY="YOUR_API_KEY"
```

Windows PowerShell:

```powershell
$env:NS_API_KEY="YOUR_API_KEY"
```

In Google Colab, the key can be stored and accessed through Colab Secrets.

The narrative generator reads `narrator/findings.json` and creates a business report using the Situation, Complication, and Resolution (SCR) structure.

### Step 4: Offline Fallback

If the Gemini API key is unavailable or the API request fails, the offline fallback generates the SCR narrative directly from the verified findings.

The offline function requires:
- No API key
- No network request
- No paid API usage

### Step 5: Accuracy Validation

The online and offline narratives are checked against these five verified findings:

- Cleaned revenue: INR 97,358.30
- COD return rate: 44.4%
- COD Tier-2 return rate: 54.5%
- Duplicate reconciliation delta: INR 2,501.90
- March peak revenue: INR 20,318.90

The actual Gemini output is saved in `narrator/sample_output.txt` for reproducible accuracy checking.

## Data Flow

SQL relational layer → Python/Pandas analysis → `findings.json` → Gemini SCR narrative or offline fallback.

All reported business figures originate from the verified SQL and Python analysis results.


### Run the Narrative Generator

From the project root directory, run:

`python narrator/generate_narrative.py`

The script automatically reads `narrator/findings.json`.
It uses Gemini when an API key is available and automatically uses the offline SCR fallback if the API key is missing or the API request fails.
