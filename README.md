# NYC 311 Service Operations Dashboard

**DS620 Data Visualization — Final Project**

**Portfolio author:** Ismail Alanazi (co-developed as a collaborative academic project)  
**Dashboard platform:** Tableau  
**Project repository:** https://github.com/asmaeil4848-ui/DS620-NYC311-Visualization

## Project overview

This project gives NYC 311 operations managers a way to explore how recorded service requests differ across New York City’s five boroughs. The dashboard brings together four linked views: request volumes, open-request percentages, complaint mix, and median response durations by complaint type and borough.

**Data scope:** The dashboard uses 30 aggregate rows representing **58,202 historical requests**, including **11,634 marked open**. These are summaries, not 58,202 individual case records, and they are not live NYC 311 data. The exact observation period cannot be confirmed from the secondary summary files.

## Essential project files

| Path | Role |
|---|---|
| [`workbook/NYC311_Tableau_Dashboard.twbx`](workbook/NYC311_Tableau_Dashboard.twbx) | Packaged interactive Tableau workbook |
| [`data/NYC311_Tableau_Ready.csv`](data/NYC311_Tableau_Ready.csv) | The exact CSV connected to Tableau; also included in the workbook |
| [`data/raw/311_Service_Requests_from_2010_to_Present_20250828.csv`](data/raw/311_Service_Requests_from_2010_to_Present_20250828.csv) | Original 31.9 MB historical export, identical to the publisher’s original file |
| [`data/ORIGINAL_DATA_SOURCE.md`](data/ORIGINAL_DATA_SOURCE.md) | Official raw-data download and data lineage |
| [`data/source/`](data/source/) | Published borough and category aggregates, including the selected 25-row subset |
| [`report/PROJECT_REPORT_PUBLIC.md`](report/PROJECT_REPORT_PUBLIC.md) | Public project analysis without student IDs or email addresses |
| [`presentation/SLIDES_OVERVIEW.md`](presentation/SLIDES_OVERVIEW.md) | Slide summaries; the PowerPoint is provided separately in the LMS package |
| [`code/verify_data.py`](code/verify_data.py) | Optional checks for the counts and the CSV embedded in the workbook; it does not build the dashboard |

The source-summary CSVs are kept under `data/source/` for transparency, but they are not needed to open the workbook. The original 31.9 MB export is included under `data/raw/`, with its publisher attribution documented in `data/ORIGINAL_DATA_SOURCE.md`.

The CSV connected to Tableau is the complete analytical dataset for this dashboard. It contains aggregate data, not individual case records.

## How to open and review the project

1. Download the `.twbx` file and open it in Tableau Desktop or Tableau Reader.
2. Open **NYC 311 — Service Operations** and review the four charts. Select a borough in the workload chart to apply the configured filter.
3. **Optional:** From the repository root, run `python code/verify_data.py` to check the published counts and the workbook’s embedded CSV. It uses only Python’s standard library; Python is not needed to view the workbook.
4. Read `presentation/SLIDES_OVERVIEW.md` for a slide-by-slide summary. The final PowerPoint is provided separately in the LMS package and has not been added to GitHub.

*GitHub stores the workbook for download; it does not run the interactive Tableau dashboard in a browser.*

## Findings

- The historical summaries contain **58,202 requests**, of which **11,634 (20.0%)** were marked open.
- Queens (**17,609**) and Brooklyn (**16,987**) together account for **59.4%** of the requests.
- Brooklyn has the most open records (**3,700**); Staten Island has the highest open share (**30.2%**).
- “All other complaints” accounts for **31,133 requests (53.5%)**. The five named categories make up the rest.
- Missed Collection has relatively long recorded medians: **90.7 hours in Manhattan**, compared with **30.8 hours in Queens**.

## Important limitations

Open status comes from an archived snapshot and does not show the current backlog. The secondary summaries do not include dated case-level records, population denominators, or response-time distributions within each group. Do not add the repeated borough percentages together or replace the five blank residual-category medians with zeros. Treat these findings as pointers for further investigation, not as evidence of cause and effect.

## Sources

- [NYC Open Data — 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9)
- [NYC 311 Data Cleaning — published summary preparation](https://github.com/madelineswallows/NYC-311-Data-Cleaning)
- [Tableau dashboard documentation](https://help.tableau.com/current/pro/desktop/en-us/dashboards_create.htm)

**Privacy:** The public repository leaves out the university cover, student IDs, and institutional email addresses. Submit the full signed university report through the LMS.
