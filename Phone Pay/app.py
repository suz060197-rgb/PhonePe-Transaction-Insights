import streamlit as st
import pandas as pd
import psycopg2
import plotly.express as px

from sklearn.ensemble import IsolationForest
from sklearn.cluster import KMeans


# basic page setup (kept it simple for now)
st.set_page_config(layout="wide")
st.title("🚀 PhonePe Transaction Insights Dashboard")


# ------------------ DB CONNECTION ------------------
# quick connection setup (might move to env later)
try:
    connection = psycopg2.connect(
        host="localhost",
        database="phonepe",
        user="postgres",
        password="power@123",
        port=5432
    )
except Exception as err:
    st.error("DB connection failed... check creds maybe?")
    st.stop()


# ------------------ LOAD DATA ------------------
# loading all tables upfront — not super optimized but works fine for now
agg_df = pd.read_sql("SELECT * FROM aggregated_transaction", connection)
map_data = pd.read_sql("SELECT * FROM map_transaction", connection)
pin_data = pd.read_sql("SELECT * FROM top_pincode", connection)
insurance_df = pd.read_sql("SELECT * FROM insurance", connection)


# ------------------ SIDEBAR FILTERS ------------------
st.sidebar.header("Filters")

selected_states = st.sidebar.multiselect(
    "Select State",
    options=agg_df["state"].unique()
)

selected_years = st.sidebar.multiselect(
    "Select Year",
    options=sorted(agg_df["year"].unique())
)


# applying filters (keeping it readable instead of chaining)
filtered_df = agg_df.copy()

if selected_states:
    filtered_df = filtered_df[filtered_df["state"].isin(selected_states)]

if selected_years:
    filtered_df = filtered_df[filtered_df["year"].isin(selected_years)]


# ------------------ KPI SECTION ------------------
# quick summary numbers
total_amt = filtered_df["amount"].sum()
total_txn = filtered_df["count"].sum()

st.metric("💰 Total Amount", f"{total_amt:,.0f}")
st.metric("📊 Total Transactions", f"{total_txn:,.0f}")


# ------------------ CATEGORY BREAKDOWN ------------------
st.subheader("💳 Payment Category")

fig_cat = px.pie(
    filtered_df,
    names="category",
    values="amount"
)
st.plotly_chart(fig_cat, use_container_width=True)


# ------------------ TREND ------------------
st.subheader("📈 Yearly Trend")

trend_df = (
    filtered_df
    .groupby("year")["amount"]
    .sum()
    .reset_index()
)

trend_chart = px.line(trend_df, x="year", y="amount")
st.plotly_chart(trend_chart, use_container_width=True)


# ------------------ DISTRICT VIEW ------------------
st.subheader("📍 Top Districts")

district_df = map_data.groupby("district")["amount"].sum().reset_index()
district_df = district_df.sort_values("amount", ascending=False).head(10)

st.plotly_chart(
    px.bar(district_df, x="district", y="amount"),
    use_container_width=True
)


# ------------------ PINCODE VIEW ------------------
st.subheader("📮 Top Pincodes")

pin_df = pin_data.groupby("pincode")["amount"].sum().reset_index()
pin_df = pin_df.sort_values(by="amount", ascending=False).head(10)

st.plotly_chart(
    px.bar(pin_df, x="pincode", y="amount"),
    use_container_width=True
)


# ------------------ INSURANCE ------------------
st.subheader("🛡 Insurance Insights")

ins_state_df = insurance_df.groupby("state")["amount"].sum().reset_index()

st.plotly_chart(
    px.bar(ins_state_df, x="state", y="amount"),
    use_container_width=True
)


# ------------------ USER ENGAGEMENT ------------------
st.subheader("👤 User Engagement")

eng_df = filtered_df.groupby("state")["count"].sum().reset_index()

st.plotly_chart(
    px.bar(eng_df, x="state", y="count"),
    use_container_width=True
)


# ------------------ FRAUD DETECTION (STATE LEVEL) ------------------
st.subheader("🚨 Fraud Detection (State Level)")

state_summary = (
    filtered_df
    .groupby("state")[["amount", "count"]]
    .sum()
    .reset_index()
)

# small dataset check (ran into errors earlier without this)
if len(state_summary) > 2:
    model = IsolationForest(contamination=0.15, random_state=42)
    preds = model.fit_predict(state_summary[["amount", "count"]])

    state_summary["fraud_flag"] = preds
    state_summary["fraud_flag"] = state_summary["fraud_flag"].map({
        1: "Normal",
        -1: "Fraud"
    })
else:
    state_summary["fraud_flag"] = "Not enough data"

st.plotly_chart(
    px.bar(state_summary, x="state", y="amount", color="fraud_flag"),
    use_container_width=True
)


# ------------------ FRAUD BY CATEGORY ------------------
st.subheader("💳 Fraud by Category")

cat_summary = (
    filtered_df
    .groupby("category")[["amount", "count"]]
    .sum()
    .reset_index()
)

if len(cat_summary) > 2:
    model2 = IsolationForest(contamination=0.15, random_state=42)
    cat_summary["fraud_flag"] = model2.fit_predict(cat_summary[["amount", "count"]])
    cat_summary["fraud_flag"] = cat_summary["fraud_flag"].map({
        1: "Normal",
        -1: "Fraud"
    })
else:
    cat_summary["fraud_flag"] = "N/A"

st.plotly_chart(
    px.bar(cat_summary, x="category", y="amount", color="fraud_flag"),
    use_container_width=True
)


# ------------------ HIGH RISK STATES ------------------
st.subheader("⚠️ High Risk States")

high_risk_df = state_summary[state_summary["fraud_flag"] == "Fraud"]

# just showing raw table for now
st.dataframe(high_risk_df)


# ------------------ SEGMENTATION ------------------
st.subheader("👥 Customer Segmentation")

seg_df = state_summary.copy()
n = len(seg_df)

st.write(f"Data points available: {n}")

# handled small dataset cases manually (kmeans complains otherwise)
if n >= 3:
    km = KMeans(n_clusters=3, random_state=42)
    seg_df["cluster"] = km.fit_predict(seg_df[["amount", "count"]])
elif n == 2:
    km = KMeans(n_clusters=2, random_state=42)
    seg_df["cluster"] = km.fit_predict(seg_df[["amount", "count"]])
else:
    seg_df["cluster"] = 0   # fallback

st.plotly_chart(
    px.scatter(
        seg_df,
        x="amount",
        y="count",
        color=seg_df["cluster"].astype(str),
        hover_data=["state"]
    ),
    use_container_width=True
)


# ------------------ PRODUCT INSIGHT ------------------
st.subheader("📦 Product Insight")

# quick hack to find top category
if not filtered_df.empty:
    top_category = filtered_df.groupby("category")["amount"].sum().idxmax()
    st.success(f"Focus on: {top_category}")
else:
    st.warning("No data after filters")


# ------------------ DOWNLOAD ------------------
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Data",
    data=csv_data,
    file_name="filtered_data.csv"
)