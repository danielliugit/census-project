# Final Project Part 1: The Data
# Use this IDE for importing and visualizing Data Source #2

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the Census income data (ACS 5-Year 2022, Table S1901)
# This has median household income for every Massachusetts town
df = pd.read_csv('ACSST5Y2022.S1901-Data.csv', skiprows=1)

# Keep only town name and median household income
df = df[['Geographic Area Name', 'Estimate!!Households!!Median income (dollars)']]
df.columns = ['town', 'median_income']

# Clean up town names to match shapefile
df['town'] = df['town'].str.replace(' town, Massachusetts', '', regex=False)
df['town'] = df['town'].str.replace(' city, Massachusetts', '', regex=False)
df['town'] = df['town'].str.upper()

# Remove any bad rows
df = df[df['median_income'] != '-']
df['median_income'] = pd.to_numeric(df['median_income'], errors='coerce')
df = df.dropna()

print(df.head(10))
print('Total towns:', len(df))

# Plot a histogram
df['median_income'].plot(kind='hist', bins=30, color='steelblue')
plt.title('Distribution of Median Household Income Across MA Towns')
plt.xlabel('Median Household Income ($)')
plt.ylabel('Number of Towns')
plt.savefig('income_histogram.png')
