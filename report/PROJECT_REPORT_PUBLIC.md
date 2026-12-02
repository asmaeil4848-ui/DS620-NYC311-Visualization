# Where should NYC 311 service teams focus?

*DS620 Data Visualization — Public academic project report*

## Abstract
This project examines historic published NYC 311 service-request summaries to support prioritization of service operations investigations. The project dataset contains **30 aggregate groups representing 58,202 requests** from five boroughs; **11,634 records** were marked open in the archived source. Four coordinated Tableau views compare borough workloads, open percentages, complaint mix, and complaint-specific median durations.

## Data source and preparation
The analysis uses published 311 borough summary tables and selected complaint-by-borough summaries derived from NYC Open Data. The input contains five borough totals and 25 named complaint-by-borough counts. Five residual rows ("All other complaints") were calculated by subtracting the named category counts from each borough total, creating a complete six-group representation per borough. Their **median durations were not provided and are deliberately blank**, not zero.

The source filename refers to an **August 2025 export**, but this does not establish the exact event-date range. The data **are not real-time** and do **not** include 58,202 individual records.

### Data dictionary
| Field | Meaning |
|---|---|
| Borough | Five NYC boroughs |
| Complaint Type | Five named complaint categories, plus residual group |
| Requests | Count per borough × category group |
| Open Percent | Open records / borough total × 100, repeated on every complaint group in a borough |
| Median Response Hours | Source-provided complaint × borough median converted from days |
| Borough Median Hours | Borough-level source median converted from days; repeated across category rows |

**Aggregation safety:** Sum request counts across nonoverlapping categories. Do not sum borough-level open percentages or repeated borough medians. Do not pool subgroup medians to claim an overall median.

## Dashboard methods
Four Tableau worksheets make up the **NYC 311 — Service Operations** dashboard:
1. **Requests by Borough:** ordered bars of `SUM(Requests)`.
2. **Open Requests by Borough:** comparison of borough rates using `AVG(Open Percent)` to avoid summing repeated rates.
3. **Complaint Mix:** `SUM(Requests)` by complaint type, retaining "All other complaints".
4. **Response Time by Complaint:** a labeled heatmap of available complaint-by-borough `AVG(Median Response Hours)` values; no residual-group medians are imputed.

Selecting a borough in the requests view is configured to filter complaint and duration analyses. The GitHub-hosted `.twbx` file must be opened in Tableau Desktop to use these interactions.

## Findings
- **Queens:** 17,609 recorded requests; **Brooklyn:** 16,987. Combined **59.4%** of the 58,202 requests.
- **Brooklyn:** 3,700 open records (highest count). **Staten Island:** 740 of 2,454 requests open (**30.2%**, highest borough share).
- **All other complaints:** 31,133 requests (**53.5%**). Named groups total 27,069 (**46.5%**); the largest named group is **Illegal Parking (10,244)**.
- **Missed Collection:** published median durations were relatively long in several boroughs, including Manhattan (**90.7 hours**) versus Queens (**30.8 hours**).

## Recommendations and limitations
Review staff routing and case types in Queens/Brooklyn, investigate ticket-age distributions in Brooklyn, and examine Staten Island case mix before concluding the open percentage indicates performance issues. Inspect Missed Collection workflow and source case definitions before drawing conclusions from the medians. These are hypotheses for operational review, not causal claims.

No population denominators, request-level history, complete timestamps, or subgroup distributions are included; the 30-row aggregate table cannot support individual-level or time-trend inference.

## References
- City of New York. (n.d.). *311 service requests from 2020 to present* [Data set]. NYC Open Data. https://data.cityofnewyork.us/d/erm2-nwe9
- Cleveland, W. S., & McGill, R. (1984). Graphical perception. *Journal of the American Statistical Association, 79*(387), 531–554. https://doi.org/10.1080/01621459.1984.10478080
- madelineswallows. (n.d.). *NYC 311 data cleaning* [Code and data]. GitHub. https://github.com/madelineswallows/NYC-311-Data-Cleaning
