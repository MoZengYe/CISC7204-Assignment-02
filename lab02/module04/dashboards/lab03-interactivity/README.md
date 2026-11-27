# CISC7204 Assignment 02 - Module 04 Lab 03

## Add Interactivity - User Input and Callbacks

This project contains the completed lab of Module 04 Lab 03. It builds a basic
interactive Dash dashboard with a user-input component and a callback.

## Files

| File | Description |
|------|-------------|
| `dash_interactivity.py` | Main lab. Dashboard that reads the airline reporting carrier on-time performance dataset, lets the user enter a year, and plots the average monthly arrival delay time as a line chart. |
| `dash_interactivity_barplot.py` | Task 4 (practice exercise). Dashboard that shows the total number of flights to each destination state, split by reporting airline, as a bar chart for the selected year. |
| `screenshots/` | Screenshots of the running dashboards (including a screenshot after the year input is changed, showing the callback updating the chart). |

## How to run

Each script loads the airline dataset, starts the Dash development server and
prints the local address (e.g. `http://127.0.0.1:8050`). Open that address in a
browser to see the dashboard.

```bash
# Main lab
python dash_interactivity.py
# then open http://127.0.0.1:8050

# Practice exercise (bar chart)
python dash_interactivity_barplot.py
# then open http://127.0.0.1:8051
```

## What the dashboard does

- **dash_interactivity.py** — "Airline Performance Dashboard"
  - Input: a number input box for the year (default 2010, range 2010–2020).
  - Output: a line chart of `Month vs Average Flight Delay Time`.
  - The `@app.callback` decorator links the input (`input-year`) to the output
    (`line-plot`). When the year changes, the data are filtered by year,
    grouped by month, and the average arrival delay is recomputed and plotted.

- **dash_interactivity_barplot.py** — "Total number of flights to the
  destination state split by reporting airline"
  - Input: a number input box for the year (default 2010).
  - Output: a bar chart of the total number of flights to each destination
    state, coloured by reporting airline (`DestState` × `Reporting_Airline`).

## Dataset

Airline Reporting Carrier On-Time Performance dataset
(`airline_data.csv`), read directly from the URL provided in the lab.
