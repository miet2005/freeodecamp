# Medical Data Visualizer

A freeCodeCamp Data Analysis with Python project.

## Description

Visualizes and analyzes medical examination data using `pandas`, `matplotlib` and `seaborn`. Each row in `medical_examination.csv` is a patient, and the columns hold body measurements, blood test results and lifestyle choices. The project explores how these relate to cardiovascular disease.

`medical_data_visualizer.py` does the following:

- Adds an `overweight` column using BMI (weight in kg divided by height in meters squared). A BMI above 25 is `1`, otherwise `0`.
- Normalizes `cholesterol` and `gluc` so that `0` is always good and `1` is always bad.
- `draw_cat_plot()` draws a categorical plot with the counts of `cholesterol`, `gluc`, `smoke`, `alco`, `active` and `overweight`, split by `cardio` (0 and 1). It saves the chart as `catplot.png`.
- `draw_heat_map()` removes incorrect data, calculates the correlation matrix and draws a heat map with the upper triangle masked. It saves the chart as `heatmap.png`.

Data cleaning for the heat map removes rows where:

- diastolic pressure is higher than systolic
- height or weight is below the 2.5th percentile or above the 97.5th percentile

## Usage

```py
import medical_data_visualizer

medical_data_visualizer.draw_cat_plot()
medical_data_visualizer.draw_heat_map()
```

Each function returns a matplotlib figure.

## Files

- `medical_data_visualizer.py`: the two chart functions
- `medical_examination.csv`: the dataset
- `main.py`: runs the functions and the unit tests
- `test_module.py`: unit tests

## Run

```
pip install pandas matplotlib seaborn numpy
python main.py
```