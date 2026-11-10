#!/usr/bin/env python3

import pandas as pd  # Pandas = "Python Data Analysis Library"
import pandas_datareader as pdr  # remote data access for pandas
import matplotlib.pyplot as plt
from matplotlib import style
import datetime as dt

# Pandas datareader: sub package that allows one to create a dataframe from various internet data sources:
# Yahoo! Finance, Google Finance, St.Louis FED (FRED), World Bank, Google Analytics, etc.
# https://pandas-datareader.readthedocs.io/en/latest/

# Resources:
# Federal Reserve Economic Data (FRED): https://fred.stlouisfed.org/
# Gross Domestic Product (GDP): https://fred.stlouisfed.org/series/GDP
# Dow Jones Industrial Average (DJIA): https://fred.stlouisfed.org/series/DJIA
# S&P 500 (SP500): https://fred.stlouisfed.org/series/SP500
# Nasdaq Composite: https://fred.stlouisfed.org/series/NASDAQCOM
# Pandas Datareader & FRED: https://medium.com/swlh/pandas-datareader-federal-reserve-economic-data-fred-a360c5795013

start = dt.datetime(2016, 1, 1)
# end = dt.datetime(2024, 10, 15)
end = dt.datetime.now()  # current date and time
# for "end": *must* use Python function for current day/time

# Read data into Pandas DataFrame
# single series
# df = pdr.DataReader("GDP", "fred", start, end)

# multiple series
df = pdr.DataReader(["DJIA", "SP500"], "fred", start, end)

print("\nPrint number of records: ")
print(len(df))

# Why is it important to run the following print statement...
print(df.columns)

print("\nPrint data frame: ")
print(df)  # Note: for efficiency, only prints 60--not *all* records

print("\nPrint first five lines:")
# Note: "Date" is lower than the other columns as it is treated as an index
print(df.head())

print("\nPrint last five lines:")
print(df.tail())

print("\nPrint first 2 lines:")
print(df.head(2))

print("\nPrint last 2 lines:")
print(df.tail(2))

# Only example: MUST find different style to use!
style.use('fivethirtyeight')

df['DJIA'].plot()
df['SP500'].plot()
plt.legend()
plt.show()