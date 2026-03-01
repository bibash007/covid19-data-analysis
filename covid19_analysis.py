# COVID-19 Data Analysis Project
# Author: Bibash Pandey
# Description: Analyzing global COVID-19 trends using Python

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# -----------------------------------------------
# STEP 1: Load the dataset
# Download from: https://www.kaggle.com/datasets/josephassaker/covid19-global-dataset
# or use: https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv
# -----------------------------------------------

url = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv"
df = pd.read_csv(url)

# Quick look at the data
print("Shape:", df.shape)
print(df.head())
print(df.columns.tolist())

# -----------------------------------------------
# STEP 2: Clean and filter the data
# -----------------------------------------------

# Keep only relevant columns
cols = ['location', 'date', 'total_cases', 'new_cases', 'total_deaths', 'new_deaths', 'total_vaccinations']
df = df[cols]

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

# Drop rows where total_cases is missing
df = df.dropna(subset=['total_cases'])

# Focus on a few countries for comparison
countries = ['Nepal', 'India', 'United States', 'United Kingdom', 'World']
df_filtered = df[df['location'].isin(countries)]

print("\nFiltered data shape:", df_filtered.shape)

# -----------------------------------------------
# STEP 3: Total cases over time for selected countries
# -----------------------------------------------

plt.figure(figsize=(12, 6))

for country in ['India', 'United States', 'United Kingdom']:
    country_data = df_filtered[df_filtered['location'] == country]
    plt.plot(country_data['date'], country_data['total_cases'], label=country)

plt.title('Total COVID-19 Cases Over Time', fontsize=14)
plt.xlabel('Date')
plt.ylabel('Total Cases')
plt.legend()
plt.tight_layout()
plt.savefig('total_cases_over_time.png')
plt.show()
print("Plot saved: total_cases_over_time.png")

# -----------------------------------------------
# STEP 4: Daily new cases - bar chart for Nepal
# -----------------------------------------------

nepal = df_filtered[df_filtered['location'] == 'Nepal'].copy()
nepal = nepal.dropna(subset=['new_cases'])

# Group by month to make the chart readable
nepal['month'] = nepal['date'].dt.to_period('M')
monthly_nepal = nepal.groupby('month')['new_cases'].sum().reset_index()
monthly_nepal['month'] = monthly_nepal['month'].astype(str)

plt.figure(figsize=(14, 5))
plt.bar(monthly_nepal['month'], monthly_nepal['new_cases'], color='steelblue')
plt.title('Monthly New COVID-19 Cases in Nepal', fontsize=14)
plt.xlabel('Month')
plt.ylabel('New Cases')
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig('nepal_monthly_cases.png')
plt.show()
print("Plot saved: nepal_monthly_cases.png")

# -----------------------------------------------
# STEP 5: Death rate analysis (total deaths / total cases)
# -----------------------------------------------

# Get latest data for each country
latest = df_filtered.groupby('location').last().reset_index()

# Calculate death rate percentage
latest['death_rate'] = (latest['total_deaths'] / latest['total_cases']) * 100
latest = latest.dropna(subset=['death_rate'])

print("\nDeath Rate by Country:")
print(latest[['location', 'total_cases', 'total_deaths', 'death_rate']])

# Bar chart for death rate
plt.figure(figsize=(8, 5))
plt.bar(latest['location'], latest['death_rate'], color=['red', 'orange', 'blue', 'green', 'purple'])
plt.title('COVID-19 Death Rate by Country (%)', fontsize=14)
plt.xlabel('Country')
plt.ylabel('Death Rate (%)')
plt.tight_layout()
plt.savefig('death_rate_comparison.png')
plt.show()
print("Plot saved: death_rate_comparison.png")

# -----------------------------------------------
# STEP 6: Vaccination progress comparison
# -----------------------------------------------

vacc_data = df_filtered[df_filtered['location'].isin(['Nepal', 'India', 'United States'])]
vacc_data = vacc_data.dropna(subset=['total_vaccinations'])

plt.figure(figsize=(12, 5))
for country in ['Nepal', 'India', 'United States']:
    c = vacc_data[vacc_data['location'] == country]
    plt.plot(c['date'], c['total_vaccinations'], label=country)

plt.title('Vaccination Progress Over Time', fontsize=14)
plt.xlabel('Date')
plt.ylabel('Total Vaccinations')
plt.legend()
plt.tight_layout()
plt.savefig('vaccination_progress.png')
plt.show()
print("Plot saved: vaccination_progress.png")

# -----------------------------------------------
# STEP 7: Summary statistics
# -----------------------------------------------

print("\n--- Summary Statistics ---")
for country in countries:
    c_data = df_filtered[df_filtered['location'] == country]
    total_c = c_data['total_cases'].max()
    total_d = c_data['total_deaths'].max()
    print(f"{country}: Total Cases = {total_c:,.0f} | Total Deaths = {total_d:,.0f}")
