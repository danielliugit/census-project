import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import geopandas as gpd

# Load the Massachusetts towns shapefile
# This gives us the geographic boundaries for all 351 towns
towns = gpd.read_file('./TOWNSSURVEY_POLYM.shp')
print(towns.head())

# Plot a basic map to confirm the shapefile loaded correctly
towns.plot()
plt.title('Massachusetts Towns')
plt.savefig('map.png')