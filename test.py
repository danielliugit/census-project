import pandas as pd
import geopandas as gpd

# Load shapefile
towns = gpd.read_file('./TOWNSSURVEY_POLYM.shp')
print(towns['TOWN'].head(10))