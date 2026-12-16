# Fast Food Cheat Meals vs Workout Burn

An interactive data analysis project exploring fast food meal calories, nutrition, and estimated exercise time to burn those calories. The project includes a Streamlit app, a Power BI report, an analysis notebook, and CSV datasets.

## Live App

[Open the interactive Streamlit app](https://fast-food-cheat-meal-vs-workout-burn-analysis-ryarxzeiivpvpk8l.streamlit.app/)

## Power BI Dashboard

The Power BI report is included in this repository: [Food_calories_burn_analysis_dashboard.pbix]

### Overview

<img width="1558" height="915" alt="power-bi-dashboard-overview" src="https://github.com/user-attachments/assets/3f78fecd-647e-4234-b2f1-4aa790c84e22" />


### Food and nutrition

<img width="1557" height="918" alt="power-bi-dashboard-Food Neutrition" src="https://github.com/user-attachments/assets/d3e2ff56-ddd3-4af0-bffa-89dca8d02264" />


### Workout burn

<img width="1562" height="922" alt="power-bi-dashboard-WorkoutBurn" src="https://github.com/user-attachments/assets/54492c35-7f75-4956-a9ee-405697c68634" />


## What You Can Explore

The Power BI report has three pages:

- **Overview:** Order counts, calorie bands, workout tiers, age groups, and high-sodium meals.
- **Food and nutrition:** Calories and sodium across restaurant chains and meal categories.
- **Workout burn:** Estimated exercise time by activity, calorie band, fitness level, gender, and body weight.

The Streamlit app lets you filter the analysis by restaurant chain, gender, and fitness level. It also provides charts, summary metrics, filtered data, and a CSV download.

## Key Findings

Across the full dataset, the dashboards show:

- **8,000 meal records**
- **25.36%** of meals above **2,000 calories**
- In the **2,000+ calorie** band, **99.46%** of meals exceed **2,300 mg of sodium**
- The average meal is 1,603 kcal, and **25.4%** of meals are over 2,000 kcal.
- **46%** of meals have more than** 2,300 mg of sodium**. In the 2000+ kcal band this is **99.5%**.
- Burning one meal takes **118 minutes** of running on average.
- **Females** average more running time than** males (129 vs 109 min)**, mainly because of lower body weight.
- Chains are almost identical (1,575 to 1,622 kcal), so the data does not support ranking them.


These figures summarize this project’s dataset; they are not official nutrition information for the restaurant chains.

## Project Files

- `app.py` — Streamlit dashboard.
- `fast_food_cheat_meal_workout_burn.csv` — Dataset used by the app and notebook.
- `fast_food_clean.csv` — Cleaned dataset.
- `fast_food_cheat_meal_workout_burn_analysis.ipynb` — Analysis notebook and MySQL setup.
- `Food_calories_burn_analysis_dashboard.pbix` — Power BI report.
- `requirements.txt` — Python dependencies.
- `power-bi-overview.png`, `power-bi-food-nutrition.png`, `power-bi-workout-burn.png` — Dashboard screenshots.
