# Superstore Sales & Profitability Analysis

## Project Overview

This project analyzes sales and profitability data from a retail Superstore using Python

The goal is to explore business performance, identify trends, and understand which categories, regions, and customer segments generate the most profit

The project includes data cleaning, exploratory data analysis, and an interactive dashboard

## Dataset

The dataset was downloaded from Kaggle

- **Name:** Superstore Dataset
- **Author:** Vivek468
- **Source:** [Kaggle – Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- **Records:** 9,994
- **Columns:** 21

## Tools Used

- Python
- Pandas
- Plotly
- Streamlit
- Jupyter Notebook
- VS Code

## Project Steps

**Data Cleaning**

The original dataset was checked and prepared for analysis. Dates and data types were corrected, and the cleaned dataset was saved separately

**Exploratory Data Analysis**

I explored sales and profitability across product categories, regions, customer segments, and time periods. I also analyzed the relationship between discounts and profit

**Interactive Dashboard**

I created a dashboard using Streamlit and Plotly, with interactive filters and charts to explore business performance

## Key Findings

- Technology generated the highest sales and profit among product categories
- Furniture had a much lower profit margin (2.49%) than Technology (17.40%) and Office Supplies (17.04%)
- The West region generated the highest sales and profit
- Home Office had the highest profit margin among customer segments (14.03%)
- Higher discount levels were associated with lower profitability. Negative total profit started appearing at the 30% discount level
- Higher sales do not always mean higher profitability

## How to Run

Install the required libraries:

pip install pandas plotly streamlit

Run the dashboard from the project folder:

streamlit run dashboard.py

## Conclusion

This project allowed me to practice the main steps of a data analysis project, from cleaning and exploring data to building an interactive dashboard and identifying useful business insights
