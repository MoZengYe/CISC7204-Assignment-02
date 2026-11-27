"""
CISC7204 Assignment 02 - Module 04 Lab 02
Dash Basics - HTML and Core Components

Author: Mo Zengye

Creates a basic Dash dashboard for the airline reporting carrier on-time
performance dataset. The dashboard has three components:

  1. the title of the application        -> html.H1()
  2. a description of the application    -> html.P()
  3. a pie chart of the proportion of the distance groups by flights
                                         -> dcc.Graph()

Run with:  python dash_basics.py
Then open the printed address (default http://127.0.0.1:8050) in a browser.
"""

# Import required packages
import pandas as pd
import plotly.express as px
import dash
from dash import dcc
from dash import html

def load_data():
    """Read the airline dataset and sample 500 data points (random_state=42)."""
    airline_data = pd.read_csv(
        'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/'
        'IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/airline_data.csv',
        encoding="ISO-8859-1",
        dtype={'Div1Airport': str, 'Div1TailNum': str,
               'Div2Airport': str, 'Div2TailNum': str})

    # Randomly sample 500 data points. Setting the random state to be 42 so that
    # we get the same result.
    return airline_data.sample(n=500, random_state=42)

def create_pie_chart(data):
    """Proportion of distance group (250 mile distance interval group) by flights."""
    return px.pie(data, values='Flights', names='DistanceGroup',
                  title='Distance group proportion by flights')

data = load_data()
fig = create_pie_chart(data)

# Create a dash application
app = dash.Dash(__name__)

# Get the layout of the application and adjust it.
# Create an outer division using html.Div and add the title to the dashboard
# using the html.H1 component.
# TASK 3 produced:  html.H1('Airline Dashboard',
#                           style={'textAlign': 'center', 'color': '#503D36', 'font-size': 40})
# The exercise of the lab asks to update the title and the font size, which is
# the version used below.
app.layout = html.Div(children=[
    html.H1('Airline On-time Performance Dashboard',
            style={'textAlign': 'center', 'color': '#503D36', 'font-size': 50}),

    # Add a description about the graph using the HTML P (paragraph) component.
    html.P('Proportion of distance group (250 mile distance interval group) by flights.',
           style={'textAlign': 'center', 'color': '#F57241'}),

    # Finally, add the graph component with the pie chart created above.
    dcc.Graph(figure=fig),
])

# Run the application
if __name__ == '__main__':
    app.run(debug=True, port=8050)
