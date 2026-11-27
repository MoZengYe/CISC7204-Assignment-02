# CISC7204 Assignment 02 — Module 04 Lab 02 (Dash Basics — HTML and Core Components)

Author: Mo Zengye

This folder is the project space for Module 04 Lab 02. It contains the Dash
application `dash_basics.py` and the screenshots of the running dashboard.

## Goal

Create a dashboard that displays the **proportion of flights running under
specific distance groups**. A distance group is a 250-mile distance interval
(group 2 covers 500 miles = 250 + 250).

The dashboard has three components:

1. the title of the application — `html.H1()`
2. a description of the application — `html.P()`
3. the pie chart of the distance group proportion — `dcc.Graph()`

Dataset: Airline Reporting Carrier On-Time Performance (500 randomly sampled
rows, `random_state=42`).

## How to run

```bash
pip install pandas dash
python dash_basics.py
```

The application serves on `http://127.0.0.1:8050`; open that address in a
browser. To stop the running application, press **Ctrl + C** in the terminal
that launched it.

## Tasks completed

| Task | What was done |
| --- | --- |
| TASK 1 | Imported pandas / plotly.express / dash, read `airline_data.csv`, sampled 500 rows, created the pie chart `px.pie(data, values='Flights', names='DistanceGroup', ...)`. |
| TASK 2 | Created `app = dash.Dash(__name__)` and the layout skeleton with an outer `html.Div`. |
| TASK 3 | Added the application title with `html.H1`, centred, colour `#503D36`, font size 40. |
| TASK 4 | Added the description with `html.P`, centred, colour `#F57241`. |
| TASK 5 | Passed the pie chart to `dcc.Graph(figure=fig)`. |
| TASK 6 | Ran `python dash_basics.py`, noted the port number and opened the dashboard in the browser. |

## Exercise (practice task)

The dashboard title was changed from *"Airline Dashboard"* (font-size 40) to
*"Airline On-time Performance Dashboard"* (font-size 50):

```python
html.H1('Airline On-time Performance Dashboard',
        style={'textAlign': 'center', 'color': '#503D36', 'font-size': 50}),
```

After saving the change the application was relaunched with
`python dash_basics.py` and the updated title was confirmed in the browser.

**Command used to stop the running application:** `Ctrl + C`
