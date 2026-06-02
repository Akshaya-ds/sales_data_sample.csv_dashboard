import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main {
    background-color: #f8fafc;
}

h1 {
    text-align: center;
}

[data-testid="metric-container"] {
    background-color: white;
    border: 1px solid #e5e7eb;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------

df = pd.read_csv(
    "sales_data_sample.csv",
    encoding="latin1"
)

# ---------------- HEADER ----------------

st.title("📊 Sales Analytics Dashboard")

st.markdown(
    "Analyze sales performance, customer behavior and business trends."
)

st.divider()

# ---------------- SIDEBAR ----------------

st.sidebar.header("🎛 Filters")

selected_year = st.sidebar.selectbox(
    "Select Year",
    sorted(df["YEAR_ID"].unique())
)

selected_deal = st.sidebar.multiselect(
    "Select Deal Size",
    df["DEALSIZE"].unique(),
    default=df["DEALSIZE"].unique()
)

filtered_df = df[
    (df["YEAR_ID"] == selected_year)
    &
    (df["DEALSIZE"].isin(selected_deal))
]

# ---------------- KPI CARDS ----------------

total_sales = filtered_df["SALES"].sum()

total_orders = filtered_df["ORDERNUMBER"].nunique()

total_customers = filtered_df["CUSTOMERNAME"].nunique()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💰 Total Sales",
        f"${total_sales:,.0f}"
    )

with col2:
    st.metric(
        "📦 Orders",
        total_orders
    )

with col3:
    st.metric(
        "👥 Customers",
        total_customers
    )

st.divider()

# ---------------- MONTHLY SALES ----------------

st.subheader("📈 Monthly Sales Trend")

monthly_sales = (
    filtered_df.groupby("MONTH_ID")["SALES"]
    .sum()
    .reset_index()
)

fig = px.line(
    monthly_sales,
    x="MONTH_ID",
    y="SALES",
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ---------------- TWO CHARTS ----------------

left, right = st.columns(2)

with left:

    st.subheader("📦 Product Performance")

    product_sales = (
        filtered_df.groupby("PRODUCTLINE")["SALES"]
        .sum()
        .reset_index()
        .sort_values(
            by="SALES",
            ascending=False
        )
    )

    fig = px.bar(
        product_sales,
        x="PRODUCTLINE",
        y="SALES"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("🌍 Top Countries")

    country_sales = (
        filtered_df.groupby("COUNTRY")["SALES"]
        .sum()
        .reset_index()
        .sort_values(
            by="SALES",
            ascending=False
        )
        .head(10)
    )

    fig = px.bar(
        country_sales,
        x="COUNTRY",
        y="SALES"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ---------------- PIE CHART ----------------

st.subheader("🥧 Deal Size Distribution")

deal_sales = (
    filtered_df.groupby("DEALSIZE")["SALES"]
    .sum()
    .reset_index()
)

fig = px.pie(
    deal_sales,
    names="DEALSIZE",
    values="SALES",
    hole=0.4
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ---------------- TOP CUSTOMERS ----------------

st.subheader("🏆 Top 10 Customers")

top_customers = (
    filtered_df.groupby("CUSTOMERNAME")["SALES"]
    .sum()
    .sort_values(
        ascending=False
    )
    .head(10)
)

st.dataframe(
    top_customers,
    use_container_width=True
)

# ---------------- DATASET ----------------

with st.expander("📄 View Dataset"):
    st.dataframe(
        filtered_df,
        use_container_width=True
    )

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    "<center>Built by Akshaya 🚀</center>",
    unsafe_allow_html=True
)