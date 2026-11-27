# CISC7204 Assignment 02 - Module 04 Lab 04

## Flight Delay Time Statistics Dashboard

This project contains the completed lab of Module 04 Lab 04. It builds a Dash
dashboard that analyzes the different types of flight delay of the airline
reporting carrier on-time performance dataset.

## Files

| File | Description |
|------|-------------|
| `flight_delay.py` | Main lab. Dashboard "Flight Delay Time Statistics" that reports, for a user-selected year, the monthly average of five delay types (carrier, weather, NAS, security and late aircraft) as five line charts. |
| `flight_details.py` | Exercise (practice task). Same dashboard with the title changed to "Flight Details Statistics Dashboard" and font-size 35. |
| `screenshots/` | Screenshots of the running dashboards. |

## How to run

Each script loads the airline dataset, starts the Dash development server and
prints the local address (e.g. `http://127.0.0.1:8052`). Open that address in a
browser to see the dashboard.

```bash
# Main lab
python flight_delay.py
# then open http://127.0.0.1:8052

# Exercise (renamed title)
python flight_details.py
# then open http://127.0.0.1:8053
```

## What the dashboard does

- Input: a number input box for the year (default 2010, range 2010–2020).
- Output: five line charts, each reporting the monthly average of a delay type
  for the selected year, coloured by reporting airline:
  - carrier delay (`carrier-plot`)
  - weather delay (`weather-plot`)
  - NAS delay (`nas-plot`)
  - security delay (`security-plot`)
  - late aircraft delay (`late-plot`)
- The callback decorator uses a list of five `Output`s and one `Input`. A
  helper function `compute_info()` computes the five average dataframes, and the
  callback `get_graph()` turns each into a `plotly.express` line chart.

## Dataset

Airline Reporting Carrier On-Time Performance dataset
(`airline_data.csv`), read directly from the URL provided in the lab.
