# Mean-Variance-Standard Deviation Calculator

A freeCodeCamp Data Analysis with Python project.

## Description

`calculate()` in `mean_var_std.py` takes a list of 9 numbers, converts it into a 3 x 3 NumPy array, and returns the mean, variance, standard deviation, max, min, and sum along both axes and for the flattened matrix.

## Usage

```py
from mean_var_std import calculate

calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
```

Returns a dictionary in this format (each value is `[axis 0 (columns), axis 1 (rows), flattened]`):

```py
{
  'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
  'variance': [[6.0, 6.0, 6.0], [0.666..., 0.666..., 0.666...], 6.666...],
  'standard deviation': [[2.449..., 2.449..., 2.449...], [0.816..., 0.816..., 0.816...], 2.581...],
  'max': [[6, 7, 8], [2, 5, 8], 8],
  'min': [[0, 1, 2], [0, 3, 6], 0],
  'sum': [[9, 12, 15], [3, 12, 21], 36]
}
```

If the list does not contain exactly nine numbers, it raises `ValueError("List must contain nine numbers.")`.

## Files

- `mean_var_std.py`: the `calculate()` function
- `main.py`: runs the function and the unit tests
- `test_module.py`: unit tests

## Run

```
pip install numpy
python main.py
```
