# CISC7204 Assignment 02 - Module 05 Practice Project - Part 02

## Creating Dashboards (Australia Wildfire Dashboard)

This project contains the completed dashboard of the Module 05 practice
project. It builds a Dash dashboard for the Australian wildfire dataset
(`Historical_Wildfires.csv`).

## Files

| File | Description |
|------|-------------|
| `Dash_wildfire.py` | "Australia Wildfire Dashboard". Lets the user select a region (radio items) and a year (dropdown) and displays a pie chart of the monthly average estimated fire area and a bar chart of the monthly average count of pixels for presumed vegetation fires. |
| `screenshots/` | Screenshots of the running dashboard (default and after the region/year is changed). |

## How to run

The script loads the wildfire dataset, starts the Dash development server and
prints the local address (e.g. `http://127.0.0.1:8054`). Open that address in a
browser.

```bash
python Dash_wildfire.py
# then open http://127.0.0.1:8054
```

## What the dashboard does

- Title: "Australia Wildfire Dashboard".
- Input components:
  - `dcc.RadioItems` (id `region`) to select the region
    (NSW, NT, QL, SA, TA, VI, WA).
  - `dcc.Dropdown` (id `year`) to select the year.
- Output components (id `plot1`, `plot2`):
  - a pie chart of the monthly average estimated fire area for the selected
    region and year;
  - a bar chart of the monthly average count of pixels for presumed vegetation
    fires for the selected region and year.
- The callback `reg_year_display()` filters the data by region and year, groups
  it by month and returns the two figures.

## Dataset

`Historical_Wildfires.csv`, read directly from the URL provided in the lab.
