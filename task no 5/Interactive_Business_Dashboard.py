# -----------------------------
# 1 Import Libraries
# -----------------------------
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1 Streamlit page config
# -----------------------------
st.set_page_config(
    page_title="Superstore Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# 2 Load Dataset
# -----------------------------
data = pd.read_csv("SuperStore_data.csv", encoding='latin1')

# -----------------------------
# 3 Title
# -----------------------------
st.title("📊 Superstore Business Dashboard")
st.markdown("Welcome! Use the sidebar to filter your data and explore insights.")

# -----------------------------
# 4 Sidebar Filters
# -----------------------------
st.sidebar.header("🔎 Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=data["Region"].unique(),
    default=data["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    options=data["Category"].unique(),
    default=data["Category"].unique()
)

sub_category = st.sidebar.multiselect(
    "Select Sub-Category",
    options=data["Sub-Category"].unique(),
    default=data["Sub-Category"].unique()
)

# -----------------------------
# 5 Apply Filters
# -----------------------------
filtered_data = data[
    (data["Region"].isin(region)) &
    (data["Category"].isin(category)) &
    (data["Sub-Category"].isin(sub_category))
]

# -----------------------------
# 6 KPIs in columns
# -----------------------------
total_sales = filtered_data["Sales"].sum()
total_profit = filtered_data["Profit"].sum()
total_orders = filtered_data["Order ID"].nunique()

col1, col2, col3 = st.columns(3)
col1.metric("💰 Total Sales", f"${total_sales:,.2f}")
col2.metric("📈 Total Profit", f"${total_profit:,.2f}")
col3.metric("🛒 Total Orders", total_orders)

# -----------------------------
# 7 Top 5 Customers
# -----------------------------
st.subheader("🏆 Top 5 Customers by Sales")
top_customers = (
    filtered_data.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

fig1, ax1 = plt.subplots(figsize=(8,4))
sns.barplot(
    x=top_customers.values,
    y=top_customers.index,
    palette="viridis",
    ax=ax1
)
ax1.set_xlabel("Sales ($)")
ax1.set_ylabel("Customer")
ax1.set_title("Top Customers")
st.pyplot(fig1)

# -----------------------------
# 8 Sales by Category
# -----------------------------
st.subheader("📊 Sales by Category")
category_sales = filtered_data.groupby("Category")["Sales"].sum().sort_values(ascending=False)

fig2, ax2 = plt.subplots(figsize=(8,4))
sns.barplot(
    x=category_sales.index,
    y=category_sales.values,
    palette="coolwarm",
    ax=ax2
)
ax2.set_ylabel("Sales ($)")
ax2.set_xlabel("Category")
ax2.set_title("Sales by Category")
ax2.set_xticklabels(ax2.get_xticklabels(), rotation=30)
st.pyplot(fig2)

# -----------------------------
# 9 Profit by Region
# -----------------------------
st.subheader("🌍 Profit by Region")
region_profit = filtered_data.groupby("Region")["Profit"].sum().sort_values(ascending=False)

fig3, ax3 = plt.subplots(figsize=(8,4))
sns.barplot(
    x=region_profit.index,
    y=region_profit.values,
    palette="magma",
    ax=ax3
)
ax3.set_ylabel("Profit ($)")
ax3.set_xlabel("Region")
ax3.set_title("Profit by Region")
st.pyplot(fig3)

# -----------------------------
# 10 Optional: Heatmap of Sales vs Category and Region
# -----------------------------
st.subheader("🟢 Sales Heatmap by Category & Region")
pivot_table = filtered_data.pivot_table(
    index="Category",
    columns="Region",
    values="Sales",
    aggfunc="sum"
)

fig4, ax4 = plt.subplots(figsize=(8,5))
sns.heatmap(pivot_table, annot=True, fmt=".0f", cmap="YlGnBu", ax=ax4)
ax4.set_title("Sales Heatmap")
st.pyplot(fig4)