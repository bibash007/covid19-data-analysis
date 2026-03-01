# COVID-19 Global Data Analysis

A data analysis project exploring global COVID-19 trends using Python and real-world data.

## Overview

This project analyzes the COVID-19 pandemic dataset to understand how the virus spread across different countries, compare death rates, and visualize vaccination progress over time. The dataset is sourced from Our World in Data (OWID), which is updated regularly and widely used in research.

## Dataset

- **Source:** [Our World in Data - COVID-19 Dataset](https://github.com/owid/covid-19-data)
- **Format:** CSV
- **Key columns used:** `location`, `date`, `total_cases`, `new_cases`, `total_deaths`, `new_deaths`, `total_vaccinations`

## Technologies Used

- Python 3.x
- Pandas
- NumPy
- Matplotlib

## Project Structure

```
covid19-data-analysis/
│
├── covid19_analysis.py       # Main analysis script
├── README.md                 # Project documentation
├── total_cases_over_time.png # Output visualization
├── nepal_monthly_cases.png   # Output visualization
├── death_rate_comparison.png # Output visualization
└── vaccination_progress.png  # Output visualization
```

## What This Project Does

1. **Loads and cleans** the global COVID-19 dataset
2. **Filters data** for selected countries: Nepal, India, United States, United Kingdom
3. **Visualizes total cases** over time for major countries
4. **Analyzes monthly new cases** specifically for Nepal
5. **Calculates death rates** and compares across countries
6. **Tracks vaccination progress** over time

## How to Run

1. Clone this repository
```bash
git clone https://github.com/yourusername/covid19-data-analysis.git
cd covid19-data-analysis
```

2. Install required libraries
```bash
pip install pandas numpy matplotlib
```

3. Run the analysis
```bash
python covid19_analysis.py
```

The script will automatically download the dataset and generate all visualizations.

## Key Findings

- The United States recorded the highest total cases among the countries analyzed
- Nepal saw major spikes during the second wave in 2021
- Vaccination rollout was significantly faster in developed countries compared to Nepal
- Death rates varied across countries due to differences in healthcare infrastructure and reporting

## Author

**Bibash Pandey**  
BSc (Hons) Computing Student — Itahari International College (London Metropolitan University)  
[LinkedIn](https://www.linkedin.com/in/bibash-pandey-b53888258/)
