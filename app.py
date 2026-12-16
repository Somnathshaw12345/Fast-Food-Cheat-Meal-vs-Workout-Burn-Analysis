import os
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

st.set_page_config(page_title="Fast Food vs Workout Burn", layout="wide")
sns.set_theme(style="whitegrid")

CSV = Path(__file__).parent / "fast_food_cheat_meal_workout_burn.csv"
WEIGHT_ORDER = ["Up to 60 kg", "60-75 kg", "75-90 kg", "90+ kg"]
BURN_COLS = {"Walking": "walking_burn_time_min", "Cycling": "cycling_burn_time_min",
             "Running": "running_burn_time_min", "HIIT": "hiit_burn_time_min"}
CORR_COLS = ["item_count", "total_calories", "fat_grams", "sugar_grams", "protein_grams",
             "sodium_mg", "consumer_age", "consumer_weight_kg", "running_burn_time_min"]
FILTERS = [("fast_food_chain", "Fast Food Chain"), ("consumer_gender", "Gender"),
           ("fitness_level", "Fitness level")]


@st.cache_data
def load(source):
    df = pd.read_csv(source)
    df["age_group"] = pd.cut(df.consumer_age, [17, 25, 35, 45, 55, 65],
                             labels=["18-25", "26-35", "36-45", "46-55", "56-65"]).astype(str)
    df["weight_group"] = pd.cut(df.consumer_weight_kg, [0, 60, 75, 90, 200],
                                labels=WEIGHT_ORDER).astype(str)
    df["calorie_band"] = pd.cut(df.total_calories, [0, 1000, 1500, 2000, 10000],
                                labels=["Up to 1000", "1001-1500", "1501-2000", "2000+"]).astype(str)
    df["over_daily_calories"] = (df.total_calories > 2000).astype(int)
    df["high_sodium"] = (df.sodium_mg > 2300).astype(int)
    return df


# ---------- charts ----------
def calories_hist(df):
    fig, ax = plt.subplots()
    sns.histplot(df.total_calories, bins=40, ax=ax)
    ax.axvline(2000, color="red", linestyle="--")
    ax.set_title("Calories per meal (red line = 2000 kcal)")
    return fig


def tier_counts(df):
    fig, ax = plt.subplots()
    sns.countplot(data=df, y="workout_shock_tier",
                  order=df.workout_shock_tier.value_counts().index, ax=ax)
    ax.set_title("Meals by workout shock tier")
    return fig


def burn_by_exercise(df):
    means = df[list(BURN_COLS.values())].mean()
    fig, ax = plt.subplots()
    sns.barplot(x=list(BURN_COLS), y=means.values, ax=ax)
    ax.set_ylabel("Minutes")
    ax.set_title("Average time to burn one meal")
    return fig


def calories_vs_running(df):
    fig, ax = plt.subplots()
    sns.scatterplot(data=df, x="total_calories", y="running_burn_time_min",
                    hue="weight_group", hue_order=WEIGHT_ORDER, s=10, alpha=0.5, ax=ax)
    ax.set_title("Calories vs running time, by body weight")
    return fig


def correlation(df):
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.heatmap(df[CORR_COLS].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
    ax.set_title("Correlation heatmap")
    return fig


def show(container, fig):
    container.pyplot(fig)
    plt.close(fig)


# ---------- MySQL questions ----------
QUESTIONS = {
    "What are the headline numbers?": """
SELECT COUNT(*) AS orders, ROUND(AVG(total_calories)) AS avg_calories,
       ROUND(AVG(running_burn_time_min)) AS avg_run_min,
       ROUND(100 * AVG(over_daily_calories), 1) AS pct_over_2000_kcal,
       ROUND(100 * AVG(high_sodium), 1) AS pct_over_2300_mg_sodium
FROM meals""",
    "Which chain has the highest average calories?": """
SELECT fast_food_chain, COUNT(*) AS orders,
       ROUND(AVG(total_calories)) AS avg_calories, ROUND(AVG(sodium_mg)) AS avg_sodium,
       RANK() OVER (ORDER BY AVG(total_calories) DESC) AS calorie_rank
FROM meals GROUP BY fast_food_chain ORDER BY calorie_rank""",
    "How do meal categories compare nutritionally?": """
SELECT meal_category, ROUND(AVG(total_calories)) AS avg_calories,
       ROUND(AVG(fat_grams), 1) AS avg_fat, ROUND(AVG(sugar_grams), 1) AS avg_sugar,
       ROUND(AVG(protein_grams), 1) AS avg_protein
FROM meals GROUP BY meal_category ORDER BY avg_calories DESC""",
    "How many meals fall in each workout shock tier?": """
SELECT workout_shock_tier, COUNT(*) AS orders,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_orders
FROM meals GROUP BY workout_shock_tier ORDER BY orders DESC""",
    "How do fitness level and gender change burn time?": """
SELECT fitness_level, consumer_gender,
       ROUND(AVG(consumer_weight_kg), 1) AS avg_weight,
       ROUND(AVG(total_calories)) AS avg_calories,
       ROUND(AVG(running_burn_time_min), 1) AS avg_run_min
FROM meals GROUP BY fitness_level, consumer_gender ORDER BY avg_run_min DESC""",
    "What are the 3 highest-calorie meals in each chain?": """
WITH ranked AS (
    SELECT fast_food_chain, order_id, meal_category, total_calories, running_burn_time_min,
           ROW_NUMBER() OVER (PARTITION BY fast_food_chain
                              ORDER BY total_calories DESC, order_id) AS rn
    FROM meals
)
SELECT * FROM ranked WHERE rn <= 3 ORDER BY fast_food_chain, rn""",
    "How do sodium and burn time change with calories?": """
SELECT calorie_band, COUNT(*) AS orders, ROUND(AVG(sodium_mg)) AS avg_sodium,
       ROUND(100 * AVG(high_sodium), 1) AS pct_high_sodium,
       ROUND(AVG(running_burn_time_min)) AS avg_run_min
FROM meals GROUP BY calorie_band ORDER BY MIN(total_calories)""",
    "How do age groups compare?": """
SELECT age_group, COUNT(*) AS orders, ROUND(AVG(total_calories)) AS avg_calories,
       ROUND(AVG(sugar_grams), 1) AS avg_sugar
FROM meals GROUP BY age_group ORDER BY age_group""",
}


def get_mysql_config():
    """Read MySQL settings from Streamlit Secrets, then local environment variables."""
    try:
        secrets = st.secrets["mysql"]
    except (KeyError, FileNotFoundError):
        secrets = {}

    config = {
        "host": secrets.get("host") or os.getenv("MYSQL_HOST"),
        "username": secrets.get("username") or os.getenv("MYSQL_USER"),
        "password": secrets.get("password") or os.getenv("MYSQL_PASSWORD"),
        "database": secrets.get("database") or os.getenv("MYSQL_DATABASE") or "fastfood",
    }
    port = secrets.get("port") or os.getenv("MYSQL_PORT") or 3306
    try:
        config["port"] = int(port)
    except (TypeError, ValueError):
        return None

    if not all(config.get(key) for key in ("host", "username", "password")):
        return None
    return config


@st.cache_resource
def get_engine():
    config = get_mysql_config()
    if config is None:
        return None
    url = URL.create(
        "mysql+pymysql",
        username=config["username"],
        password=config["password"],
        host=config["host"],
        port=config["port"],
        database=config["database"],
    )
    return create_engine(url, pool_pre_ping=True)


@st.cache_data(ttl=300, show_spinner=False)
def run_query(sql):
    with get_engine().connect() as conn:
        return pd.read_sql(text(sql), conn)


def checkbox_filter(column, label, options):
    
    all_key = f"{column}__all"
    keys = {o: f"{column}__{o}" for o in options}
    for key in [all_key, *keys.values()]:
        st.session_state.setdefault(key, True)

    def toggle_all():
        for key in keys.values():
            st.session_state[key] = st.session_state[all_key]

    def sync_all():
        st.session_state[all_key] = all(st.session_state[key] for key in keys.values())

    with st.sidebar.expander(label):
        st.checkbox("Select all", key=all_key, on_change=toggle_all)
        return [o for o in options if st.checkbox(str(o), key=keys[o], on_change=sync_all)]


# ---------- page ----------
st.title("Fast food cheat meals vs workout burn")

source = CSV if CSV.exists() else st.file_uploader("Upload the CSV", type="csv")
if source is None:
    st.stop()
data = load(source)

df = data
st.sidebar.header("Filters")
for column, label in FILTERS:
    picked = checkbox_filter(column, label, sorted(data[column].unique()))
    df = df[df[column].isin(picked)]

if df.empty:
    st.warning("No orders match. Select at least one value in each filter.")
    st.stop()

kpis = [("Average calories", f"{df.total_calories.mean():,.0f}"),
        ("Average running time", f"{df.running_burn_time_min.mean():.0f} min"),
        ("Over 2000 kcal", f"{df.over_daily_calories.mean():.1%}"),
        ("Over 2300 mg sodium", f"{df.high_sodium.mean():.1%}")]
for box, (label, value) in zip(st.columns(len(kpis)), kpis):
    box.metric(label, value)

charts, table = st.tabs(["Charts", "Data And Querry Questions"])

with charts:
    left, right = st.columns(2)
    show(left, calories_hist(df))
    show(right, tier_counts(df))
    show(left, burn_by_exercise(df))
    show(right, calories_vs_running(df))
    show(st, correlation(df))

with table:
    st.dataframe(df.head(500), hide_index=True)
    st.caption(f"Showing up to 500 of {len(df):,} filtered rows.")
    st.download_button("Download filtered CSV", df.to_csv(index=False),
                       "fast_food_clean.csv", "text/csv")

    st.divider()
    st.subheader("Ask a question")
    question = st.selectbox("Question", list(QUESTIONS), label_visibility="collapsed")
    if get_mysql_config() is None:
        st.info(
            "SQL questions need a MySQL connection. On Streamlit Cloud, add a "
            "[mysql] section with your remote database details in Manage app → Settings → Secrets. "
            "For local use, set MYSQL_HOST, MYSQL_PORT, MYSQL_DATABASE, MYSQL_USER, and MYSQL_PASSWORD."
        )
    else:
        try:
            st.dataframe(run_query(QUESTIONS[question].strip()), hide_index=True)
        except Exception as e:
            st.error("Could not connect to MySQL or run the selected query.")
            st.caption(f"{type(e).__name__}: {getattr(e, 'orig', e)}")
