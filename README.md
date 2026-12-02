# NYC 311 — Service Operations Dashboard | DS620

**Authors:** Ismail Alanazi and Hamad AlRashoud  
**Course:** DS620 Data Visualization — Final Project  
**Dashboard platform:** Tableau  
**Project repository:** https://github.com/asmaeil4848-ui/DS620-NYC311-Visualization

## Project overview
This project helps NYC 311 operations managers explore differences in recorded service requests across New York City's five boroughs. The dashboard includes four linked views: request volumes, open-request percentages, complaint mix, and complaint-by-borough median response durations.

**Data scope:** The source contains **30 aggregate rows representing 58,202 historical requests** (11,634 marked open). These are **not 58,202 individual case-level records** and are **not live NYC 311 data**. The exact observation date range cannot be verified from the secondary summary extracts.

## Essential project files

| Path | Role |
|---|---|
| [workbook/NYC311_Tableau_Dashboard.twbx](workbook/NYC311_Tableau_Dashboard.twbx) | Packaged interactive Tableau workbook |
| [data/NYC311_Tableau_Ready.csv](data/NYC311_Tableau_Ready.csv) | **The one exact CSV connected to Tableau**, also packaged inside the workbook |
| [data/raw/311_Service_Requests_from_2010_to_Present_20250828.csv](data/raw/311_Service_Requests_from_2010_to_Present_20250828.csv) | **Original full historical raw export**, 31.9 MB, identical to the publisher's original file |
| [data/ORIGINAL_DATA_SOURCE.md](data/ORIGINAL_DATA_SOURCE.md) | Official raw dataset download and precise data lineage |
| [data/source/](data/source/) | Original published borough + full category aggregates and selected 25-row subset |
| [report/PROJECT_REPORT_PUBLIC.md](report/PROJECT_REPORT_PUBLIC.md) | Public academic analysis without student IDs or emails |
| [presentation/SLIDES_OVERVIEW.md](presentation/SLIDES_OVERVIEW.md) | Slide summaries; PowerPoint is currently provided separately in the LMS package |
| [code/verify_data.py](code/verify_data.py) | **Optional QA code**: verifies counts and checks workbook-embedded CSV; does not build the dashboard |

Original source-summary CSVs are preserved under `data/source/` for transparency. They are **not required** to open the packaged workbook. The 31.9 MB original historical raw CSV is now also included in `data/raw/` and retains the original publisher's attribution in `data/ORIGINAL_DATA_SOURCE.md`. The CSV in `data/` is the **complete analytical dataset used by the submitted dashboard**, not raw case-level data.

## How to reproduce and view
1. Download the `.twbx` file and open it in Tableau Desktop or Tableau Reader.
2. Open **NYC 311 — Service Operations**, view the four charts, and select a borough in the workload chart to apply the configured filter.
3. **Optional:** Run `python code/verify_data.py` from the repository root to audit the published counts and embedded CSV. It uses only Python's standard library. Python is not needed to view the Tableau workbook.
4. Read the slide summary in `presentation/SLIDES_OVERVIEW.md`, or open the final PowerPoint included separately in the LMS package. The `.pptx` has not yet been added to GitHub.

*GitHub stores the workbook; it does not run the interactive Tableau dashboard directly in a browser.*

## Findings
- **58,202** total historical requests; **11,634 open**, or 20.0%.
- Queens (**17,609**) and Brooklyn (**16,987**) jointly account for **59.4%** of requests.
- Brooklyn has the greatest number of open records (**3,700**); Staten Island has the highest open share (**30.2%**).
- All other complaints: **31,133** requests, or **53.5%** of the sample. The five named categories account for the remainder.
- Missed Collection has relatively long recorded subgroup medians: **90.7 hours in Manhattan**, versus **30.8 hours in Queens**.

### Important limitations
Open status is an archived snapshot, not an indicator of current backlog. The secondary aggregate source lacks dated request-level records, population denominators, and within-group response-time distributions. Repeated borough percentages must not be summed, and the five blank residual-category median values must not be replaced with zeros. Interpret findings as investigation priorities, not causal evidence.

## Sources
- [NYC Open Data — 311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9)
- [NYC 311 Data Cleaning — published summary preparation](https://github.com/madelineswallows/NYC-311-Data-Cleaning)
- [Tableau dashboard documentation](https://help.tableau.com/current/pro/desktop/en-us/dashboards_create.htm)

**Privacy:** The public repository omits the official university cover, student IDs, and institutional email addresses. The full signed university report belongs in the LMS submission.
