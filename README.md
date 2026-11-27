# CISC7204 Assignment 02 — Data Visualization with Python

| | |
|---|---|
| **Course** | CISC7204-001-F Data Science and Data Visualization (2026-1), University of Macau |
| **Author** | Mo Zengye |
| **GitHub** | [@MoZengYe](https://github.com/MoZengYe) |
| **Status** | Completed |

A public showcase copy of my CISC7204 Assignment 02 work. It brings together
ten executed Jupyter notebooks, five Dash dashboard projects, 224 evidence
screenshots, and a written screenshot-description document.

> **Naming note:** `lab01/` and `lab02/` are the two lab handout sets used in
> Assignment 02. They do **not** mean Assignment 01 and Assignment 02.

## Visual Highlights

| Data exploration | Text visualisation |
|---|---|
| ![Area plot of immigration to Canada](docs/previews/immigration-area-plot.png) | ![Alice in Wonderland word cloud](docs/previews/alice-word-cloud.png) |

| Regression analysis | Bubble plot |
|---|---|
| ![Immigration regression plot](docs/previews/immigration-regression.png) | ![China and India bubble plot](docs/previews/bubble-plot.png) |

| Continent share | Automobile sales trend |
|---|---|
| ![Continent share of immigration](docs/previews/continent-share.png) | ![Automobile sales trend](docs/previews/automobile-sales-trend.png) |

| Flight delay dashboard | Automobile sales dashboard |
|---|---|
| ![Flight delay dashboard](docs/previews/flight-delay-dashboard.jpg) | ![Automobile sales dashboard](docs/previews/automobile-sales-dashboard.jpg) |

## What Is Included

- **10 executed notebooks** with saved outputs and explanatory markdown.
- **7 Python dashboard scripts** across five Dash projects.
- **224 high-resolution screenshots** recording the completed lab work.
- **A screenshot description document** in both
  [DOCX](docs/screenshot-descriptions.docx) and
  [Markdown](docs/screenshot-descriptions.md) form.
- **Reproducibility files**: `requirements.txt` and `.gitignore`.

## Repository Map

```text
.
├── lab01/                  # First Assignment 02 lab set
│   ├── module01/
│   │   ├── notebooks/
│   │   └── screenshots/
│   ├── module02/
│   ├── module03/
│   ├── module04/
│   │   └── dashboards/lab02-dash-basics/
│   └── module05/
├── lab02/                  # Second Assignment 02 lab set
│   ├── module01/
│   ├── module02/
│   ├── module03/
│   ├── module04/
│   │   └── dashboards/
│   │       ├── lab03-interactivity/
│   │       └── lab04-flight-delays/
│   └── module05/
│       └── dashboards/
│           ├── practice-wildfire/
│           └── final-automobile-sales/
├── docs/
│   ├── previews/
│   ├── screenshot-descriptions.docx
│   ├── screenshot-descriptions.md
│   └── data-sources.md
├── requirements.txt
└── .gitignore
```

## Lab Index

### First lab set — `lab01/`

| Module | Lab | Focus | Materials |
|---|---|---|---|
| 01 | Lab 01 | Exploring and pre-processing data with pandas | [Notebook](lab01/module01/notebooks/module01_lab01.ipynb) · 18 screenshots |
| 02 | Lab 01 | Area plots, histograms, and bar charts | [Notebook](lab01/module02/notebooks/module02_lab01.ipynb) · 24 screenshots |
| 02 | Lab 02 | Pie charts, box plots, scatter plots, and bubble plots | [Notebook](lab01/module02/notebooks/module02_lab02.ipynb) · 27 screenshots |
| 03 | Lab 01 | Waffle charts, word clouds, and regression plots | [Notebook](lab01/module03/notebooks/module03_lab01.ipynb) · 34 screenshots |
| 04 | Lab 01 | Plotly graph objects and Plotly Express | [Notebook](lab01/module04/notebooks/module04_lab01.ipynb) · 24 screenshots |
| 04 | Lab 02 | Dash basics: HTML and core components | [Dashboard](lab01/module04/dashboards/lab02-dash-basics) · 1 screenshot |
| 05 | Practice Lab 01 | Analysing wildfire activity in Australia | [Notebook](lab01/module05/notebooks/module05_practice_lab01.ipynb) · 15 screenshots |
| 05 | Final Lab 01 | Matplotlib, Seaborn, and Folium visualisations | [Notebook](lab01/module05/notebooks/module05_final_lab01.ipynb) · 21 screenshots |

### Second lab set — `lab02/`

| Module | Lab | Focus | Materials |
|---|---|---|---|
| 01 | Lab 02 | Introduction to Matplotlib and line plots | [Notebook](lab02/module01/notebooks/module01_lab02.ipynb) · 16 screenshots |
| 02 | Lab 03 | Plotting directly with Matplotlib | [Notebook](lab02/module02/notebooks/module02_lab03.ipynb) · 17 screenshots |
| 03 | Lab 02 | Maps and geospatial visualisation with Folium | [Notebook](lab02/module03/notebooks/module03_lab02.ipynb) · 15 screenshots |
| 04 | Lab 03 | Dash user input and callbacks | [Dashboard](lab02/module04/dashboards/lab03-interactivity) · 4 screenshots |
| 04 | Lab 04 | Flight delay statistics dashboard | [Dashboard](lab02/module04/dashboards/lab04-flight-delays) · 4 screenshots |
| 05 | Practice Lab 02 | Australia wildfire dashboard | [Dashboard](lab02/module05/dashboards/practice-wildfire) · 2 screenshots |
| 05 | Final Lab 02 | Automobile sales statistics dashboard | [Dashboard](lab02/module05/dashboards/final-automobile-sales) · 2 screenshots |

## Reproduce the Work

The notebooks already contain saved outputs, so they can be read directly on
GitHub. To execute them locally:

```bash
git clone https://github.com/MoZengYe/CISC7204-Assignment-02.git
cd CISC7204-Assignment-02
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Internet access is required because the notebooks and dashboard scripts fetch
the course datasets from their original course-hosted URLs. Raw datasets are
not redistributed in this repository.

Each dashboard has its own README with the exact launch command and port:

| Dashboard | Entry point | Port |
|---|---|---|
| Dash basics | `lab01/module04/dashboards/lab02-dash-basics/dash_basics.py` | 8050 |
| Dash interactivity | `lab02/module04/dashboards/lab03-interactivity/dash_interactivity.py` | 8050 |
| Dash interactivity bar chart | `lab02/module04/dashboards/lab03-interactivity/dash_interactivity_barplot.py` | 8051 |
| Flight delay statistics | `lab02/module04/dashboards/lab04-flight-delays/flight_delay.py` | 8052 |
| Flight details exercise | `lab02/module04/dashboards/lab04-flight-delays/flight_details.py` | 8053 |
| Wildfire dashboard | `lab02/module05/dashboards/practice-wildfire/Dash_wildfire.py` | 8054 |
| Automobile sales dashboard | `lab02/module05/dashboards/final-automobile-sales/automobile_sales_dashboard.py` | 8055 |

Example:

```bash
cd lab02/module04/dashboards/lab04-flight-delays
python flight_delay.py
```

Then open the address printed in the terminal.

## Data Sources

All datasets are course-provided teaching datasets. See
[docs/data-sources.md](docs/data-sources.md) for the source links and the list
of files downloaded at runtime.

## Collaboration and Privacy

Some Dash dashboard exercises in Modules 04–05 were completed as a two-person
lab team. This public copy retains the technical work while removing the
partner's personal identifiers and separate submission archive. No passwords,
API keys, or private datasets are included. One captured Python warning that
contained a local environment path was replaced with a neutral message. The
lab-01 screenshots were cropped to remove the local VS Code file explorer and
window chrome.

## Limitations

- The screenshots are full-window evidence captures at different resolutions;
  they document the workflow rather than serve as publication-ready figures.
- Re-running the notebooks requires internet access to the course-hosted data
  URLs. If those URLs change, the code must be pointed at a local copy of the
  corresponding dataset.
- Dashboard layouts may show small differences under future Dash, Plotly, or
  browser versions even though the source code is unchanged.

## Licence Note

No open-source licence is asserted over course-provided material. The notebooks
and code are shared for course assessment and portfolio review; third-party
datasets and course materials remain subject to their original providers'
terms.
