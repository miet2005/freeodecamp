# Demographic Data Analyzer

A freeCodeCamp Data Analysis with Python project.

## Description

Analyzes demographic data from the 1994 Census database using Pandas. The function `calculate_demographic_data()` in `demographic_data_analyzer.py` reads `adult.data.csv` and answers these questions:

- How many people of each race are in the dataset?
- What is the average age of men?
- What percentage of people have a Bachelor's degree?
- What percentage of people with advanced education (Bachelors, Masters or Doctorate) earn more than 50K?
- What percentage of people without advanced education earn more than 50K?
- What is the minimum number of hours worked per week?
- What percentage of people working the minimum hours earn more than 50K?
- Which country has the highest percentage of people earning more than 50K, and what is that percentage?
- What is the most popular occupation for people earning more than 50K in India?

All percentages are rounded to the nearest tenth.

## Usage

```py
import demographic_data_analyzer

demographic_data_analyzer.calculate_demographic_data()
```

Pass `print_data=False` to get the results without printing them. The function returns a dictionary with all the answers.

## Files

- `demographic_data_analyzer.py`: the analysis function
- `adult.data.csv`: the dataset
- `main.py`: runs the function and the unit tests
- `test_module.py`: unit tests

## Run

```
pip install pandas
python main.py
```