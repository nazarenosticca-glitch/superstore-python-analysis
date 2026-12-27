# Superstore sales & profitability analysis

## Project overview

This project analyzes sales and profitability data from a retail superstore using python

The goal is to explore business performance, identify trends, and understand which categories, regions, and customer segments generate the most profit

The project includes data cleaning, exploratory data analysis, and an interactive dashboard

## Dataset

The dataset was downloaded from kaggle

- **Name:** Superstore Dataset
- **Author:** Vivek468
- **Source:** [Kaggle – Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- **Records:** 9,994
- **Columns:** 21

## Tools used

- Python
- Pandas
- Plotly
- Streamlit
- Jupyter Notebook
- VS Code

## Project steps

**Data cleaning**

The original dataset was checked and prepared for analysis. Dates and data types were corrected, and the cleaned dataset was saved separately

**Exploratory data analysis**

I explored sales and profitability across product categories, regions, customer segments, and time periods. I also analyzed the relationship between discounts and profit

**Interactive dashboard**

I created a dashboard using Streamlit and Plotly, with interactive filters and charts to explore business performance

## Key Findings

- Technology generated the highest sales and profit among product categories
- Furniture had a much lower profit margin (2.49%) than technology (17.40%) and office supplies (17.04%)
- The west region generated the highest sales and profit
- Home office had the highest profit margin among customer segments (14.03%)
- Higher discount levels were associated with lower profitability. Negative total profit started appearing at the 30% discount level
- Higher sales do not always mean higher profitability

## How to run

Install the required libraries:

pip install pandas plotly streamlit

Run the dashboard from the project folder:

streamlit run dashboard.py

## Conclusion

This project allowed me to practice the main steps of a data analysis project, from cleaning and exploring data to building an interactive dashboard and identifying useful business insights
