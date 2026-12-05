# Sea Level Predictor

A freeCodeCamp Data Analysis with Python project.

## Description

Analyzes a dataset of the global average sea level change since 1880 and predicts the sea level rise through the year 2050, using `pandas`, `matplotlib` and `scipy`. The dataset (`epa-sea-level.csv`) holds the yearly sea level measurements.

`draw_plot()` in `sea_level_predictor.py` does the following:

- Imports the data from `epa-sea-level.csv`.
- Draws a scatter plot with `Year` on the x-axis and `CSIRO Adjusted Sea Level` on the y-axis.
- Uses `linregress` from `scipy.stats` to calculate a line of best fit for all the data, extended through 2050.
- Calculates a second line of best fit using only the data from the year 2000 onwards, also extended through 2050. This predicts the sea level in 2050 if the rate of rise continues as it has since 2000.
- Labels the chart: x-axis `Year`, y-axis `Sea Level (inches)` and title `Rise in Sea Level`.
- Saves the chart as `sea_level_plot.png`.

## Usage

```py
import sea_level_predictor

sea_level_predictor.draw_plot()
```

The function returns the matplotlib axes of the chart.

## Files

- `sea_level_predictor.py`: the `draw_plot()` function
- `epa-sea-level.csv`: the dataset
- `main.py`: runs the function and the unit tests
- `test_module.py`: unit tests

## Run

```
pip install pandas matplotlib scipy
python main.py
```