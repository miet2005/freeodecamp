# Page View Time Series Visualizer

A freeCodeCamp Data Analysis with Python project.

## Description

Visualizes time series data using a line chart, a bar chart and box plots, built with `pandas`, `matplotlib` and `seaborn`. The dataset (`fcc-forum-pageviews.csv`) holds the number of page views each day on the freeCodeCamp.org forum from 2016-05-09 to 2019-12-03. The charts help show patterns in visits and yearly and monthly growth.

`time_series_visualizer.py` does the following:

- Imports the data and sets the `date` column as the index.
- Cleans the data by removing days in the top 2.5% and bottom 2.5% of page views.
- `draw_line_plot()` draws a line chart of daily page views. It saves the chart as `line_plot.png`.
- `draw_bar_plot()` draws a bar chart of average daily page views for each month, grouped by year. It saves the chart as `bar_plot.png`.
- `draw_box_plot()` draws two adjacent box plots: a year-wise plot (trend) and a month-wise plot (seasonality). It saves the chart as `box_plot.png`.

Each chart works on a copy of the data, so the cleaned data is never changed.

## Usage

```py
import time_series_visualizer

time_series_visualizer.draw_line_plot()
time_series_visualizer.draw_bar_plot()
time_series_visualizer.draw_box_plot()
```

Each function returns a matplotlib figure.

## Files

- `time_series_visualizer.py`: the three chart functions
- `fcc-forum-pageviews.csv`: the dataset
- `main.py`: runs the functions and the unit tests
- `test_module.py`: unit tests

## Run

```
pip install pandas matplotlib seaborn
python main.py
```