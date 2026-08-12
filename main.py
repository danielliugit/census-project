import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import geopandas as gpd
from statsmodels.nonparametric.smoothers_lowess import lowess

# This is to load the shape file I had downloaded into the page
towns = gpd.read_file('./TOWNSSURVEY_POLYM.shp')

# Load income data through the csv files 
income = pd.read_csv('ACSST5Y2022.S1901-Data.csv', skiprows=1)
income = income[['Geographic Area Name', 'Estimate!!Households!!Median income (dollars)']]
income.columns = ['town', 'median_income']
income['town'] = income['town'].str.replace(' town, .*', '', regex=True)
income['town'] = income['town'].str.replace(' city, .*', '', regex=True)
income['town'] = income['town'].str.replace(' Town city, .*', '', regex=True)
income['town'] = income['town'].str.upper()
income = income[income['median_income'] != '-']
income['median_income'] = pd.to_numeric(income['median_income'], errors='coerce')
income = income.dropna()

# Load education data through the csv files
edu = pd.read_csv('ACSST5Y2022.S1501-Data.csv', skiprows=1)
edu = edu[['Geographic Area Name', "Estimate!!Percent!!AGE BY EDUCATIONAL ATTAINMENT!!Population 25 years and over!!Bachelor's degree or higher"]]
edu.columns = ['town', 'pct_bachelors']
edu['town'] = edu['town'].str.replace(' town, .*', '', regex=True)
edu['town'] = edu['town'].str.replace(' city, .*', '', regex=True)
edu['town'] = edu['town'].str.replace(' Town city, .*', '', regex=True)
edu['town'] = edu['town'].str.upper()
edu = edu[edu['pct_bachelors'] != '-']
edu['pct_bachelors'] = pd.to_numeric(edu['pct_bachelors'], errors='coerce')
edu = edu.dropna()

# Merge all 3 datasets together to create 
merged = towns.merge(income, left_on='TOWN', right_on='town')
merged = merged.merge(edu, left_on='TOWN', right_on='town')
print(f'Towns after merge: {len(merged)}')

#for my first plot I wanted to create a side by side comparison for cloropleth graph
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
merged.plot(column='median_income', cmap='Blues', legend=True, ax=ax1)
ax1.set_title('Median Household Income by MA Town')
ax1.axis('off')
merged.plot(column='pct_bachelors', cmap='Greens', legend=True, ax=ax2)
ax2.set_title("% with Bachelor's Degree by MA Town")
ax2.axis('off')
plt.savefig('choropleth_maps.png')
plt.close()


# Creating plot number 2 with the scatter plot with LOWESS regression
plt.figure(figsize=(10, 6))
plt.scatter(merged['pct_bachelors'], merged['median_income'], alpha=0.5, color='steelblue')
smoothed = lowess(merged['median_income'], merged['pct_bachelors'], frac=0.5)
plt.plot(smoothed[:, 0], smoothed[:, 1], color='red', linewidth=2, label='LOWESS')
plt.title("Education vs. Income Across MA Towns")
plt.xlabel("% with Bachelor's Degree or Higher")
plt.ylabel('Median Household Income ($)')
plt.legend()
plt.savefig('scatter_plot.png')
plt.close()