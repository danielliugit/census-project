# Final Project Part 1: The Data
# Use this IDE for importing and visualizing Data Source #3

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the Census education data (ACS 5-Year 2022, Table S1501)
# This has the percentage of adults 25+ with a bachelor's degree for every MA town
df = pd.read_csv('ACSST5Y2022.S1501-Data.csv', skiprows=1)

# Keep town name and % with bachelor's degree or higher
df = df[['Geographic Area Name', "Estimate!!Percent!!AGE BY EDUCATIONAL ATTAINMENT!!Population 25 years and over!!Bachelor's degree or higher"]]
df.columns = ['town', 'pct_bachelors']

# Clean up town names to match shapefile
df['town'] = df['town'].str.replace(' town, Massachusetts', '', regex=False)
df['town'] = df['town'].str.replace(' city, Massachusetts', '', regex=False)
df['town'] = df['town'].str.upper()

# Remove any rows where education data is missing
df = df[df['pct_bachelors'] != '-']
df['pct_bachelors'] = pd.to_numeric(df['pct_bachelors'], errors='coerce')
df = df.dropna()

print(df.head(10))
print('Total towns:', len(df))

# Plot histogram
df['pct_bachelors'].plot(kind='hist', bins=30, color='steelblue')
plt.title("Distribution of Bachelor's Degree Attainment Across MA Towns")
plt.xlabel("% with Bachelor's Degree or Higher")
plt.ylabel('Number of Towns')
plt.savefig('education_histogram.png')