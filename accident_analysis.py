import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium

# Load the data
df = pd.read_csv('accidents.csv')

# Convert 'time' to datetime
df['time'] = pd.to_datetime(df['time'], errors='coerce')

# Extract hour for time-of-day analysis
df['hour'] = df['time'].dt.hour

# -------------------------------
# Pattern Analysis & Visualization
# -------------------------------

# 1. Accidents by Road Condition
plt.figure(figsize=(8,5))
sns.countplot(x='road_condition', data=df, order=df['road_condition'].value_counts().index)
plt.title('Accidents by Road Condition')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2. Accidents by Weather
plt.figure(figsize=(8,5))
sns.countplot(x='weather', data=df, order=df['weather'].value_counts().index)
plt.title('Accidents by Weather')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Accidents by Time of Day
plt.figure(figsize=(8,5))
sns.histplot(df['hour'], bins=24, kde=False)
plt.title('Accidents by Hour of Day')
plt.xlabel('Hour')
plt.ylabel('Number of Accidents')
plt.tight_layout()
plt.show()

# 4. Accident Severity by Road Condition & Weather
plt.figure(figsize=(10,6))
sns.boxplot(x='road_condition', y='severity', hue='weather', data=df)
plt.title('Accident Severity: Road Condition & Weather')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------
# Accident Hotspot Mapping
# -----------------------

# Center map at median latitude/longitude
lat_center, lon_center = df['latitude'].median(), df['longitude'].median()
accident_map = folium.Map(location=[lat_center, lon_center], zoom_start=12)

# Add accident locations (for larger datasets, use heatmaps or cluster markers)
for idx, row in df.iterrows():
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=3,
        color='red' if row['severity']>2 else 'orange',
        fill=True,
        fill_opacity=0.6
    ).add_to(accident_map)

# Save the map as an HTML file
accident_map.save('accident_hotspots.html')
print("Hotspot map saved as accident_hotspots.html")

# -----------------------
# Contributing Factors Summary
# -----------------------

print("\n--- Contributing Factors ---")
print("Road Conditions most associated with accidents:\n", df['road_condition'].value_counts().head())
print("Weather most associated with accidents:\n", df['weather'].value_counts().head())
print("Peak accident hours:\n", df['hour'].value_counts().head())

# Group by hour & severity for trend
severity_by_hour = df.groupby('hour')['severity'].mean()
plt.figure(figsize=(8,5))
severity_by_hour.plot()
plt.title('Average Accident Severity by Hour')
plt.xlabel('Hour')
plt.ylabel('Average Severity')
plt.tight_layout()
plt.show()