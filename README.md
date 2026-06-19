# 🌍 CarbonLens — Global CO2 Emissions Analysis

A data analysis project exploring global CO2 emissions trends, drivers, and disparities using the Our World in Data CO2 dataset (1750–2024).

## 📊 Overview
This project analyzes 50,000+ records across 79 variables to understand:
- How global CO2 emissions have changed over time
- Which countries emit the most (annually, per-capita, and historically)
- What factors (GDP, population, energy source) drive emissions
- The link between CO2 and global temperature change

## 🛠️ Tools Used
- Python
- Pandas, NumPy
- Matplotlib, Seaborn

## 📈 Visualizations
13 visualizations covering:
1. Global CO2 trend over time
2. Top 10 emitting countries
3. Coal/Oil/Gas source breakdown
4. Per-capita emissions comparison
5. India's emissions deep-dive
6. GDP vs CO2 per capita (bubble chart)
7. Population vs Total CO2
8. GDP vs Total CO2
9. Energy efficiency trend
10. Temperature change due to CO2
11. CO2 vs Methane vs Nitrous Oxide
12. Cumulative (historical) CO2 by country
13. Future emissions trend prediction

All charts are saved in the `outputs/` folder.

## 🔑 Key Insights
See [INSIGHTS.md](./INSIGHTS.md) for detailed findings, including:
- China leads in annual emissions; the U.S. leads historically
- Qatar has the highest per-capita emissions
- GDP (r=0.96) is a stronger predictor of CO2 than population (r=0.82)

## 🚀 How to Run
```bash
pip install -r requirements.txt
python analysis.py
```

## 📁 Dataset
Source: [Our World in Data — CO2 Dataset](https://github.com/owid/co2-data)