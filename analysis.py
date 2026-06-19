import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Dataset load karo
df = pd.read_csv("owid-co2-data.csv")

# Basic info dekho
print("Shape:", df.shape)
print("\nColumns:\n", df.columns.tolist())
print("\nFirst 5 rows:\n", df.head())
print("\nNull values:\n", df.isnull().sum())

# =====================
# STEP 2: DATA CLEANING
# =====================

# Sirf important columns rakhna
cols_needed = ['country', 'year', 'iso_code', 'population', 'gdp', 'co2', 
               'co2_per_capita', 'coal_co2', 'oil_co2', 'gas_co2',
               'temperature_change_from_co2', 'share_global_co2']

df_clean = df[cols_needed].copy()

# World-level data alag karo
world_df = df_clean[df_clean['country'] == 'World']

# Sirf actual countries rakhna (continents/regions hatao)
# Sirf real countries (jinka iso_code hai) - groups/regions hatao
countries_df = df_clean[df_clean['iso_code'].notna()]
countries_df = countries_df[countries_df['iso_code'].str.len() == 3]

# Null co2 wali rows hatao
countries_df = countries_df.dropna(subset=['co2'])

print("\n--- CLEANING DONE ---")
print("World data shape:", world_df.shape)
print("Countries data shape:", countries_df.shape)
print(countries_df.head())
# =====================
# STEP 3: GRAPH 1 - YEARWISE CO2
# =====================

plt.figure(figsize=(12, 5))
plt.plot(world_df['year'], world_df['co2'], color='crimson', linewidth=2)
plt.title('Global CO2 Emissions Over Time', fontsize=16)
plt.xlabel('Year')
plt.ylabel('CO2 (Million Tonnes)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('graph1_yearwise_co2.png', dpi=150)
plt.show()
print("Graph 1 saved!")

# =====================
# STEP 4: GRAPH 2 - TOP 10 COUNTRIES
# =====================

latest_year = countries_df['year'].max()
latest = countries_df[countries_df['year'] == latest_year]
top10 = latest.nlargest(10, 'co2')

plt.figure(figsize=(12, 6))
bars = plt.barh(top10['country'], top10['co2'], color=sns.color_palette("Reds_r", 10))
plt.title(f'Top 10 CO2 Emitting Countries ({latest_year})', fontsize=16)
plt.xlabel('CO2 (Million Tonnes)')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('graph2_top10_countries.png', dpi=150)
plt.show()
print("Graph 2 saved!")

# =====================
# STEP 6: GRAPH 4 - PER CAPITA CO2
# =====================

latest_percapita = countries_df[countries_df['year'] == latest_year]
latest_percapita = latest_percapita.dropna(subset=['co2_per_capita'])

# Sirf bade population wale countries lo (chhote islands ka data noisy hota hai)
latest_percapita = latest_percapita[latest_percapita['population'] > 1_000_000]

top10_percapita = latest_percapita.nlargest(10, 'co2_per_capita')

plt.figure(figsize=(12, 6))
plt.barh(top10_percapita['country'], top10_percapita['co2_per_capita'], 
         color=sns.color_palette("Blues_r", 10))
plt.title(f'Top 10 Countries by CO2 Per Capita ({latest_year})', fontsize=16)
plt.xlabel('CO2 per Capita (Tonnes per Person)')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('graph4_percapita.png', dpi=150)
plt.show()
print("Graph 4 saved!")
# =====================
# STEP 7: GRAPH 5 - INDIA DEEP DIVE
# =====================

# =====================
# STEP 7: GRAPH 5 - INDIA DEEP DIVE
# =====================

india_df = countries_df[countries_df['country'] == 'India']
india_sources = india_df[['year', 'coal_co2', 'oil_co2', 'gas_co2']].dropna()

plt.figure(figsize=(12, 6))
plt.stackplot(india_sources['year'], 
              india_sources['coal_co2'], india_sources['oil_co2'], india_sources['gas_co2'],
              labels=['Coal', 'Oil', 'Gas'],
              colors=['#3a3a3a', '#1f9e89', '#f4a259'], alpha=0.9)
plt.legend(loc='upper left')
plt.title("India's CO2 Emissions by Source Over Time", fontsize=16)
plt.xlabel('Year')
plt.ylabel('CO2 (Million Tonnes)')
plt.tight_layout()
plt.savefig('graph5_india_sources.png', dpi=150)
plt.show()
print("Graph 5 saved!")

# =====================
# STEP 8: GRAPH 6 - GDP vs CO2 PER CAPITA
# =====================

# =====================
# STEP 8: GRAPH 6 - GDP vs CO2 PER CAPITA
# =====================

# GDP data ka khud ka latest year nikalna (CO2 data se alag ho sakta hai)
gdp_latest_year = countries_df.dropna(subset=['gdp'])['year'].max()
print(f"GDP data available till year: {gdp_latest_year}")

latest_all = countries_df[countries_df['year'] == gdp_latest_year].copy()
latest_all['gdp_per_capita'] = latest_all['gdp'] / latest_all['population']
latest_all = latest_all.dropna(subset=['gdp_per_capita', 'co2_per_capita', 'population'])
latest_all = latest_all[latest_all['population'] > 1_000_000]

plt.figure(figsize=(12, 7))
scatter = plt.scatter(latest_all['gdp_per_capita'], latest_all['co2_per_capita'],
                       s=latest_all['population']/1_000_000,  # bubble size = population
                       c=latest_all['co2'], cmap='OrRd', alpha=0.6, edgecolors='grey')

# Kuch important countries ke naam label karo
highlight = ['India', 'China', 'United States', 'Qatar', 'Germany', 'Brazil']
for country in highlight:
    row = latest_all[latest_all['country'] == country]
    if not row.empty:
        plt.annotate(country, 
                     (row['gdp_per_capita'].values[0], row['co2_per_capita'].values[0]),
                     fontsize=9, fontweight='bold')

plt.colorbar(scatter, label='Total CO2 (Million Tonnes)')
plt.xscale('log')
plt.title(f'GDP per Capita vs CO2 per Capita ({gdp_latest_year})\nBubble size = Population', fontsize=14)
plt.xlabel('GDP per Capita (log scale)')
plt.ylabel('CO2 per Capita (Tonnes)')
plt.tight_layout()
plt.savefig('graph6_gdp_vs_co2.png', dpi=150)
plt.show()
print("Graph 6 saved!")

# =====================
# STEP 9: GRAPH 7 - POPULATION FACTOR
# =====================

pop_data = countries_df[countries_df['year'] == latest_year].copy()
pop_data = pop_data.dropna(subset=['population', 'co2'])
pop_data = pop_data[pop_data['population'] > 1_000_000]

plt.figure(figsize=(10, 7))
plt.scatter(pop_data['population'], pop_data['co2'], alpha=0.6, color='teal', edgecolors='black')

top10_for_labels = pop_data.nlargest(10, 'co2')
for _, row in top10_for_labels.iterrows():
    plt.annotate(row['country'], 
                 (row['population'], row['co2']),
                 fontsize=9, fontweight='bold')

plt.xscale('log')
plt.yscale('log')
plt.title(f'Population vs Total CO2 Emission ({latest_year})', fontsize=15)
plt.xlabel('Population (log scale)')
plt.ylabel('Total CO2 - Million Tonnes (log scale)')
plt.tight_layout()
plt.savefig('graph7_population_factor.png', dpi=150)
plt.show()
print("Graph 7 saved!")

# =====================
# STEP 10: GRAPH 8 - GDP FACTOR
# =====================

gdp_data = countries_df[countries_df['year'] == gdp_latest_year].copy()
gdp_data = gdp_data.dropna(subset=['gdp', 'co2'])
gdp_data = gdp_data[gdp_data['population'] > 1_000_000]

plt.figure(figsize=(10, 7))
plt.scatter(gdp_data['gdp'], gdp_data['co2'], alpha=0.6, color='darkorange', edgecolors='black')

top10_gdp_labels = gdp_data.nlargest(10, 'co2')
for _, row in top10_gdp_labels.iterrows():
    plt.annotate(row['country'], 
                 (row['gdp'], row['co2']),
                 fontsize=9, fontweight='bold')

plt.xscale('log')
plt.yscale('log')
plt.title(f'GDP vs Total CO2 Emission ({gdp_latest_year})', fontsize=15)
plt.xlabel('GDP (log scale)')
plt.ylabel('Total CO2 - Million Tonnes (log scale)')
plt.tight_layout()
plt.savefig('graph8_gdp_factor.png', dpi=150)
plt.show()
print("Graph 8 saved!")
# =====================
# STEP 11: GRAPH 9 - ENERGY EFFICIENCY OVER TIME
# =====================

efficiency_df = df[df['country'] == 'World'][['year', 'co2_per_unit_energy']].dropna()

plt.figure(figsize=(12, 5))
plt.plot(efficiency_df['year'], efficiency_df['co2_per_unit_energy'], 
         color='darkgreen', linewidth=2)
plt.title('Global Energy Efficiency Trend (CO2 per Unit Energy)', fontsize=15)
plt.xlabel('Year')
plt.ylabel('CO2 per Unit Energy (kg CO2/kWh)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('graph9_energy_efficiency.png', dpi=150)
plt.show()
print("Graph 9 saved!")

# =====================
# STEP 12: GRAPH 10 - TEMPERATURE CHANGE
# =====================

temp_df = world_df.dropna(subset=['temperature_change_from_co2'])

plt.figure(figsize=(12, 5))
plt.fill_between(temp_df['year'], temp_df['temperature_change_from_co2'], 
                 color='orange', alpha=0.6)
plt.plot(temp_df['year'], temp_df['temperature_change_from_co2'], 
         color='darkorange', linewidth=2)
plt.title('Global Temperature Change Due to CO2', fontsize=15)
plt.xlabel('Year')
plt.ylabel('Temperature Change (°C)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('graph10_temperature.png', dpi=150)
plt.show()
print("Graph 10 saved!")


# =====================
# STEP 13: GRAPH 11 - METHANE & NITROUS OXIDE
# =====================

ghg_df = df[df['country'] == 'World'][['year', 'methane', 'nitrous_oxide', 'co2']].dropna()

plt.figure(figsize=(12, 6))
plt.plot(ghg_df['year'], ghg_df['co2'], label='CO2', color='red', linewidth=2)
plt.plot(ghg_df['year'], ghg_df['methane'], label='Methane', color='purple', linewidth=2)
plt.plot(ghg_df['year'], ghg_df['nitrous_oxide'], label='Nitrous Oxide', color='blue', linewidth=2)
plt.title('CO2 vs Methane vs Nitrous Oxide (Global)', fontsize=15)
plt.xlabel('Year')
plt.ylabel('Emissions (Million Tonnes CO2-equivalent)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('graph11_other_gases.png', dpi=150)
plt.show()
print("Graph 11 saved!")


# =====================
# STEP 14: GRAPH 12 - CUMULATIVE CO2 (HISTORICAL RESPONSIBILITY)
# =====================

cumulative_latest = countries_df_full = df[df['year'] == latest_year][['country', 'iso_code', 'cumulative_co2']].copy()
cumulative_latest = cumulative_latest[cumulative_latest['iso_code'].notna()]
cumulative_latest = cumulative_latest[cumulative_latest['iso_code'].str.len() == 3]
cumulative_latest = cumulative_latest.dropna(subset=['cumulative_co2'])
top10_cumulative = cumulative_latest.nlargest(10, 'cumulative_co2')

plt.figure(figsize=(12, 6))
plt.barh(top10_cumulative['country'], top10_cumulative['cumulative_co2'], 
         color=sns.color_palette("Purples_r", 10))
plt.title(f'Top 10 Countries by Cumulative CO2 (Historical, till {latest_year})', fontsize=15)
plt.xlabel('Cumulative CO2 (Million Tonnes)')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('graph12_cumulative_co2.png', dpi=150)
plt.show()
print("Graph 12 saved!")


# =====================
# STEP 15: GRAPH 13 - FUTURE PREDICTION (SIMPLE TREND EXTENSION)
# =====================

from numpy.polynomial import polynomial as P

recent_world = world_df[world_df['year'] >= 1990].dropna(subset=['co2'])
x = recent_world['year'].values
y = recent_world['co2'].values

coeffs = np.polyfit(x, y, 2)  # quadratic fit
poly = np.poly1d(coeffs)

future_years = np.arange(x.min(), 2040)
predicted = poly(future_years)

plt.figure(figsize=(12, 6))
plt.plot(x, y, label='Actual Data', color='crimson', linewidth=2)
plt.plot(future_years, predicted, label='Predicted Trend', color='grey', 
         linestyle='--', linewidth=2)
plt.axvline(x=x.max(), color='black', linestyle=':', alpha=0.5)
plt.title('Global CO2 Emission: Actual vs Predicted Trend (till 2040)', fontsize=15)
plt.xlabel('Year')
plt.ylabel('CO2 (Million Tonnes)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('graph13_future_prediction.png', dpi=150)
plt.show()
print("Graph 13 saved!")

# =====================
# STEP 16: KEY INSIGHTS - ALL NUMBERS
# =====================

print("\n========== KEY INSIGHTS ==========")
sources = world_df[['year', 'coal_co2', 'oil_co2', 'gas_co2']].dropna()

# 1. Overall growth
first_year = world_df['year'].min()
co2_first = world_df[world_df['year'] == first_year]['co2'].values[0]
co2_last = world_df[world_df['year'] == latest_year]['co2'].values[0]
growth_pct = ((co2_last - co2_first) / co2_first) * 100
print(f"1. Global CO2 grew from {co2_first:.1f}M tonnes ({first_year}) to {co2_last:.1f}M tonnes ({latest_year}) — a {growth_pct:.0f}% increase")

# 2. Top annual emitter
top1 = top10.iloc[0]
print(f"\n2. Top ANNUAL emitter ({latest_year}): {top1['country']} — {top1['co2']:.0f}M tonnes")

# 3. Top per-capita emitter
top1_pc = top10_percapita.iloc[0]
print(f"\n3. Top PER-CAPITA emitter: {top1_pc['country']} — {top1_pc['co2_per_capita']:.1f} tonnes/person")

# 4. Top cumulative (historical) emitter
top1_cum = top10_cumulative.iloc[0]
print(f"\n4. Top HISTORICAL/CUMULATIVE emitter: {top1_cum['country']} — {top1_cum['cumulative_co2']:.0f}M tonnes total")

# 5. India's position
india_now = countries_df[(countries_df['country'] == 'India') & (countries_df['year'] == latest_year)]
if not india_now.empty:
    print(f"\n5. India ({latest_year}): {india_now['co2'].values[0]:.0f}M tonnes total, "
          f"{india_now['co2_per_capita'].values[0]:.2f} tonnes/person")

# 6. Source breakdown
latest_sources = sources[sources['year'] == sources['year'].max()].iloc[0]
total_src = latest_sources['coal_co2'] + latest_sources['oil_co2'] + latest_sources['gas_co2']
print(f"\n6. Global energy source split ({int(latest_sources['year'])}): "
      f"Coal {latest_sources['coal_co2']/total_src*100:.0f}%, "
      f"Oil {latest_sources['oil_co2']/total_src*100:.0f}%, "
      f"Gas {latest_sources['gas_co2']/total_src*100:.0f}%")

# 7. Temperature rise
temp_first = temp_df['temperature_change_from_co2'].iloc[0]
temp_last = temp_df['temperature_change_from_co2'].iloc[-1]
print(f"\n7. Temperature change from CO2: {temp_first:.2f}°C ({int(temp_df['year'].iloc[0])}) -> "
      f"{temp_last:.2f}°C ({int(temp_df['year'].iloc[-1])})")

# 8. Energy efficiency change
eff_first = efficiency_df['co2_per_unit_energy'].iloc[0]
eff_last = efficiency_df['co2_per_unit_energy'].iloc[-1]
eff_change = ((eff_last - eff_first) / eff_first) * 100
print(f"\n8. Energy efficiency: CO2/unit energy went from {eff_first:.0f} to {eff_last:.0f} "
      f"({eff_change:.0f}% change) — {'improved' if eff_change < 0 else 'worsened'}")

# 9. GDP-CO2 correlation strength
corr_gdp = gdp_data[['gdp', 'co2']].corr().iloc[0,1]
corr_pop = pop_data[['population', 'co2']].corr().iloc[0,1]
print(f"\n9. Correlation strength: GDP-CO2 = {corr_gdp:.2f}, Population-CO2 = {corr_pop:.2f}")
print(f"   (closer to 1.0 = stronger relationship)")

print("===================================")