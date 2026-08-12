# Education and Income Inequality Across Massachusetts Towns

## Introduction
This project explores the relationship between education level and household income across all 351 towns in Massachusetts. The central question is: is there a measurable correlation between education and income, and is that inequality geographically concentrated? Using three datasets and a combination of geographic and statistical analysis, this project maps out where wealth and education are clustered in Massachusetts and visualizes the relationship between the two variables.

## Technologies
- **Python 3.11**
- **pandas** — data loading and cleaning
- **geopandas** — loading shapefiles and geographic plotting
- **matplotlib** — all visualizations
- **numpy** — numerical operations
- **statsmodels** — LOWESS regression

## File Structure
- `data1.py` — loads and plots the MassGIS shapefile
- `data2.py` — loads and plots the Census income data
- `data3.py` — loads and plots the Census education data
- `main.py` — merges all 3 datasets and produces the final choropleth maps and scatter plot

## How to Use

### Step 1 — Make sure these files are in your workspace:
- `TOWNSSURVEY_POLYM.shp` (plus .dbf, .shx, .prj)
- `ACSST5Y2022.S1901-Data.csv`
- `ACSST5Y2022.S1501-Data.csv`

### Step 2 — Run the individual data files to see initial visualizations:
python3 data1.py
python3 data2.py
python3 data3.py

### Step 3 — Run the main analysis file to produce the final maps and scatter plot:
python3 main.py

### Output files:
- `map.png` — outline map of all 351 MA towns
- `income_histogram.png` — distribution of median household income
- `education_histogram.png` — distribution of bachelor's degree attainment
- `choropleth_maps.png` — side by side maps of income and education by town
- `scatter_plot.png` — scatter plot with LOWESS regression line

## Sources
- MassGIS Data: Municipalities — https://www.mass.gov/info-details/massgis-data-municipalities
- US Census Bureau, ACS 5-Year 2022, Table S1901 — https://data.census.gov/table/ACSST5Y2022.S1901?g=040XX00US25,25$1600000
- US Census Bureau, ACS 5-Year 2022, Table S1501 — https://data.census.gov/table/ACSST5Y2023.S1501?g=040XX00US25,25$1600000

## Limitations
- 21 out of 351 towns did not match across datasets and were excluded from the final analysis
- Town level data treats all towns equally regardless of population size
- Census data is self-reported and may undercount certain communities
