# Original open-data source and data lineage

## Official government dataset

**NYC Open Data — 311 Service Requests from 2020 to Present (dataset ID `erm2-nwe9`)**

- Official dataset page: https://data.cityofnewyork.us/d/erm2-nwe9
- Dataset documentation: https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-to-Present/erm2-nwe9/about_data

This is the original NYC government service-request source. The current portal is a continuously maintained dataset, so querying it today will **not** reproduce the historical extract automatically.

## Specific historical raw export behind these charts

The analysis is based on a **secondary historical export and cleaned summaries published by madelineswallows**.

- Publisher repository: https://github.com/madelineswallows/NYC-311-Data-Cleaning
- **Original historical raw CSV (direct download):** https://raw.githubusercontent.com/madelineswallows/NYC-311-Data-Cleaning/main/data/raw/311_Service_Requests_from_2010_to_Present_20250828.csv
- File name: `311_Service_Requests_from_2010_to_Present_20250828.csv`
- GitHub-reported file size: **31,858,400 bytes (~31.9 MB)**
- Git object SHA: `321511dc53f609037c7bbde2eb5f66ca4147a60f`
- Original publisher documentation: https://github.com/madelineswallows/NYC-311-Data-Cleaning#whats-here

The date `20250828` is part of the export filename; **it is not the observation start or end date**. This is an archived sample, not a live dashboard.

The exact original publisher's raw CSV is now included locally in **`data/raw/311_Service_Requests_from_2010_to_Present_20250828.csv`** and remains available from the upstream download link. Its Git object SHA and byte size match the upstream published file.

## What is uploaded in this project?

| File | Rows | Function |
|---|---:|---|
| `data/NYC311_Tableau_Ready.csv` | **30** | **The only dataset connected to the packaged Tableau dashboard** |
| `data/source/borough_summary_source.csv` | **5** | Original published borough-level counts, open counts, and median duration |
| `data/source/agg_by_type_borough_full.csv` | **571** | Complete published complaint-by-borough source aggregate |
| `data/source/category_borough_selected_source.csv` | **25** | Five selected complaint types × five boroughs |
| `data/raw/311_Service_Requests_from_2010_to_Present_20250828.csv` | Approximately 58k individual service requests | **Original historical raw export, included for source documentation; NOT the connected Tableau dashboard CSV** |

The five selected complaint categories represent **27,069** requests; `All other complaints` is a calculated remainder of **31,133**, making the dashboard's **58,202** historical requests. There are 11,634 records marked open in the original borough summary.

The dashboard is an **aggregate analytical view**. We do not claim that the 30 rows are 30 individual service requests or that the underlying 58,202 raw records were independently cleaned in this repository.

## Why keep `code/verify_data.py`?

It is an **optional quality-assurance script**, NOT a Tableau dashboard generator. It checks:
1. The 30 unique Borough × Complaint Type aggregate rows and nonnegative request counts.
2. Totals of 58,202 requests and 11,634 open records.
3. That `All other complaints` totals 31,133.
4. That five missing medians for the calculated residual remain blank.
5. That `data/NYC311_Tableau_Ready.csv` matches the exact CSV packaged inside the `.twbx` file.

Run from the repository root: `python code/verify_data.py`. Only Python standard-library packages are required.

**The DS620 final-project guidelines do not require Python code for a Tableau project.** Keep this verification script for reproducibility, or omit it from the course submission if the professor requests only dashboard, dataset, report, and slides. Tableau runs from its packaged workbook regardless.
