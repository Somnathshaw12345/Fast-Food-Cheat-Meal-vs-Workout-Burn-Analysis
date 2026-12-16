# Fast Food Cheat Meals vs Workout Burn

An interactive project exploring the nutrition of fast food meals and the estimated exercise time needed to burn their calories. It includes a Streamlit app, a three-page Power BI report, an analysis notebook, and the project datasets.

## Live Streamlit App

[Launch the interactive app](https://fast-food-cheat-meal-vs-workout-burn-analysis-ryarxzeiivpvpk8l.streamlit.app/)

Use the filters to explore results by restaurant chain, gender, and fitness level. The app includes summary metrics, charts, a filtered data table, CSV download, and SQL questions.

## Power BI Dashboard

[Open the Power BI report file](Food_calories_burn_analysis_dashboard.pbix)

### Overview

![Power BI overview dashboard](https://github.com/user-attachments/assets/3f78fecd-647e-4234-b2f1-4aa790c84e22)

### Food and nutrition

![Power BI food and nutrition dashboard](https://github.com/user-attachments/assets/d3e2ff56-ddd3-4af0-bffa-89dca8d02264)

### Workout burn

![Power BI workout burn dashboard](https://github.com/user-attachments/assets/54492c35-7f75-4956-a9ee-405697c68634)

## What the Project Shows

- How meal calories and sodium vary across chains and meal categories.
- How orders fall across calorie bands and workout shock tiers.
- How estimated workout time varies by activity, body weight, fitness level, and gender.
- How nutritional measures relate to calories and estimated exercise time.

The Streamlit SQL question panel runs queries against an in-memory SQLite table created from the bundled CSV. It needs no external database, account, or Streamlit Secrets.

## Key Findings

Across all 8,000 records, the dashboards report:

- Average meal calories: **1,602.57 kcal**.
- Meals above 2,000 kcal: **25.36%**.
- Meals above 2,300 mg sodium: **45.98%**.
- In the 2,000+ kcal band, **99.46%** of meals exceed 2,300 mg sodium.
- Average estimated running time to burn a meal: **117.92 minutes**.
- Average estimated walking time to burn a meal: **350.15 minutes**.

The chain averages are close in this dataset, so the results do not support a meaningful calorie ranking between chains.

## Run the Streamlit App Locally

Install the app dependencies and start Streamlit from the project directory:

~~~bash
pip install -r requirements.txt
streamlit run app.py
~~~

## Project Files

- **app.py** — Streamlit dashboard and SQLite-backed SQL questions.
- **fast_food_cheat_meal_workout_burn.csv** — Dataset used by the app and notebook.
- **fast_food_clean.csv** — Cleaned dataset.
- **fast_food_cheat_meal_workout_burn_analysis.ipynb** — Analysis notebook, including a MySQL workflow for the notebook exercises.
- **Food_calories_burn_analysis_dashboard.pbix** — Power BI report.
- **requirements.txt** — Python packages required by the Streamlit app.

## Data Notes and Limitations

The project notes that the dataset appears synthetic, and restaurant chains and meal categories may be randomly paired. Treat the findings as exploratory results from this dataset, not official restaurant nutrition information or real-world consumer behavior.

Workout burn times are estimates and are not personalized health or fitness advice. The net-calorie field subtracts the thermic effect of food but does not account for a person's full daily energy needs.
