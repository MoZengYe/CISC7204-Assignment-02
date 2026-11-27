"""
CISC7204 Assignment 02 - Module 04 Lab 03 (Task 4 - Practice Exercise)
Add Interactivity - User Input and Callbacks  (Bar Chart version)

Prepared as part of a two-person lab team.

Practice exercise of Module 04 Lab 03. Creates an interactive bar-chart
dashboard for the airline reporting carrier on-time performance dataset. The
dashboard has three components:

  1. the title of the application            -> html.H1()
  2. an input box to enter the year          -> dcc.Input()
  3. a bar chart of the total number of flights to each
     destination state, split by reporting airline  -> dcc.Graph()

The callback filters the data by the selected year, groups it by destination
state and reporting airline, and returns a stacked bar chart with the total
number of flights.

Run with:  python dash_interactivity_barplot.py
Then open the printed address (default http://127.0.0.1:8051) in a browser.
"""

# 1. Import all the required libraries and read the dataset
import pandas as pd
import plotly.express as px
import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output

airline_data = pd.read_csv(
    'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/'
    'IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/airline_data.csv',
    encoding="ISO-8859-1",
    dtype={'Div1Airport': str, 'Div1TailNum': str,
           'Div2Airport': str, 'Div2TailNum': str})

# Create a dash application
app = dash.Dash(__name__)

# 2. Create the layout of the application
app.layout = html.Div(children=[
    # Give the title to the dashboard using the html.H1 component
    html.H1('Total number of flights to the destination state split by '
            'reporting airline',
            style={'textAlign': 'center', 'color': '#503D36', 'font-size': 40}),

    # Input component: an input box for the year
    html.Div(["Input Year: ", dcc.Input(id='input-year', value='2010',
                                        type='number',
                                        style={'height': '50px', 'font-size': 35})],
             style={'font-size': 40}),
    html.Br(),
    html.Br(),

    # Output component: the bar chart
    html.Div(dcc.Graph(id='bar-plot'), style={'font-size': 35}),
])

# 3. Add the callback decorator
@app.callback(Output(component_id='bar-plot', component_property='figure'),
              Input(component_id='input-year', component_property='value'))

# 4. Define the callback graph function
def get_graph(entered_year):
    # Select the data based on the entered year
    df = airline_data[airline_data['Year'] == int(entered_year)]

    # Group the data by destination state and reporting airline, then compute
    # the total number of flights in each combination
    bar_data = df.groupby(['DestState', 'Reporting_Airline'])['Flights'].sum().reset_index()

    # Total number of flights to the destination state, split by airline
    fig = px.bar(bar_data, x='DestState', y='Flights',
                 color='Reporting_Airline',
                 title='Total number of flights to the destination state '
                       'split by reporting airline')
    return fig

# 5. Run the app
if __name__ == '__main__':
    app.run(debug=True, port=8051)
