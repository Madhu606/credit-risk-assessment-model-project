import streamlit as st
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns
# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Credit Risk Analysis Dashboard",
    layout="wide"
)

# -------------------- MYSQL CONNECTION --------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Riya@098",
    database="credit_db"
)

# -------------------- QUERY --------------------
query = """
SELECT
person_age,
person_income,
person_home_ownership,
person_emp_length,
loan_intent,
loan_amnt,
loan_int_rate,
loan_status,
loan_percent_income
FROM credit_data
"""

# -------------------- LOAD DATA --------------------
df = mysql_df = pd.read_sql(query, conn)


# -------------------- THEME --------------------
theme = st.sidebar.radio(
    "Choose Theme",
    ["Light Banking", "Dark Banking"]
)

if theme == "Light Banking":
    bg = "#F9FAFB"
    card = "#FFFFFF"
    text = "#1E3A8A"
    accent = "#14B8A6"

else:
    bg = "#0F172A"
    card = "#1E293B"
    text = "#FFFFFF"
    accent = "#38BDF8"

# -------------------- CUSTOM CSS --------------------
st.markdown(
    f"""
<style>

.stApp {{
    background-color: {bg};
}}

@keyframes glow {{
  0% {{ box-shadow: 0 0 5px {accent}; }}
  50% {{ box-shadow: 0 0 20px {accent}; }}
  100% {{ box-shadow: 0 0 5px {accent}; }}
}}

.header {{
    background: {card};
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    color: {text};
    font-size: 34px;
    font-weight: bold;
    border: 2px solid {accent};
    animation: glow 2s infinite;
}}

</style>
""",
    unsafe_allow_html=True
)

# -------------------- HEADER --------------------
st.markdown(
    """
    <div class="header">
    🏦 Credit Risk Analysis Dashboard
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    f"""
    <p style='text-align:center;
    color:{text};
    font-size:18px;
    font-weight:500;'>
    Banking Loan Data Analytics • KPI Monitoring • Risk Insights • Interactive Reporting
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# -------------------- PROJECT OVERVIEW --------------------
st.markdown(
    """
    <h2 style='color:#0F766E;'>📌 Project Overview</h2>
    """,
    unsafe_allow_html=True
)

st.info(
    """
This Credit Risk Analysis Dashboard is a Data Analytics project developed to analyze
banking loan data and customer financial patterns. It provides interactive KPI tracking,
loan approval analysis, income analysis, home ownership insights, filtering options,
CSV upload support, and dynamic visualizations for business insights and reporting.

Technologies Used:
Python, Streamlit, MySQL, Pandas, Plotly, Matplotlib, SQL
"""
)

# -------------------- SIDEBAR FILTER --------------------
st.sidebar.header("Dashboard Filters")

home_filter = st.sidebar.multiselect(
    "Home Ownership",
    mysql_df["person_home_ownership"].unique()
)

filtered_df = (
    mysql_df[mysql_df["person_home_ownership"].isin(home_filter)]
    if home_filter
    else mysql_df
)

# -------------------- IMAGE --------------------
st.image(
    "https://i.imgur.com/4tS5KgC.jpeg",
    use_container_width=True
)

# -------------------- KPI CARDS --------------------
st.subheader("📊 KPI Metrics")

c1, c2, c3 = st.columns(3)

c1.metric("Total Records", len(filtered_df))

c2.metric(
    "Average Income",
    round(filtered_df["person_income"].mean(), 2)
)

c3.metric(
    "Average Loan Amount",
    round(filtered_df["loan_amnt"].mean(), 2)
)

st.markdown("---")



# -------------------- FILE UPLOAD --------------------
st.subheader("📂 Upload Dataset")

uploaded_file = st.file_uploader(
    "Upload CSV (Optional)",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("Using uploaded dataset ✅")

else:
    df = filtered_df.copy()
    st.info("Using MySQL database")

st.subheader("📌 Dataset Summary")

summary_df = pd.DataFrame({
    "Metric": [
        "Rows",
        "Columns",
        "Missing Values",
        "Duplicate Records"
    ],
    "Value": [
        len(df),
        df.shape[1],
        df.isnull().sum().sum(),
        df.duplicated().sum()
    ]
})

st.dataframe(summary_df)


st.subheader(
    "📌 Business Insights"
)

high_income = int(
    df["person_income"].max()
)

avg_income = round(
    df["person_income"].mean(),
    2
)

loan_avg = round(
    df["loan_amnt"].mean(),
    2
)

st.write(
    f"💰 Highest Income Customer: ₹{high_income}"
)

st.write(
    f"📊 Average Income: ₹{avg_income}"
)

st.write(
    f"🏦 Average Loan Amount: ₹{loan_avg}"
)

st.markdown(
    "### 💡 Banking Suggestions"
)

if loan_avg > 10000:
    st.success(
        "➡ Customers are taking high loans. Risk monitoring recommended."
    )

else:
    st.info(
        "➡ Loan amounts are moderate."
    )

# -------------------- VIEW FULL DATA --------------------
st.markdown(
    """
<span style="
font-size:38px;
font-weight:bold;
background:linear-gradient(to right,#0D9488,#000000);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;">
View Full Data
</span>
""",
    unsafe_allow_html=True
)

num_rows = st.slider(
    "Select number of rows",
    10,
    len(df),
    min(20, len(df))
)

st.write(f"Showing {num_rows} rows")

st.dataframe(df.iloc[:num_rows])



# -------------------- VIEW SINGLE ROW --------------------
st.markdown(
    """
<h3 style="
font-size:38px;
font-weight:bold;
background: linear-gradient(to right, #F06292, #000000);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
">
View Single Row
</h3>
""",
    unsafe_allow_html=True
)

row_index = st.selectbox(
    "Enter row number",
    options=range(len(df)),
    index=0
)

st.write("Selected Row:")

st.dataframe(df.iloc[[row_index]])

# -------------------- LOAN DETAILS --------------------
st.markdown(
    """
<h3 style="
font-size:38px;
font-weight:700;
background: linear-gradient(to right, #6BAF6B, #000000);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
">
Loan Details by Loan Intent
</h3>
""",
    unsafe_allow_html=True
)

df["loan_status_str"] = df["loan_status"].apply(
    lambda x: "Approved" if x == 1 else "Not Approved"
)

loan_options = ["All"] + sorted(
    df["loan_intent"].dropna().unique()
)

selected_loan = st.selectbox(
    "Select Loan Intent",
    loan_options
)

if selected_loan != "All":
    loan_filtered_df = df[
        df["loan_intent"] == selected_loan
    ]
else:
    loan_filtered_df = df.copy()

st.dataframe(
    loan_filtered_df,
    height=600
)

approval_counts = (
    loan_filtered_df["loan_status_str"]
    .value_counts()
    .reset_index()
)

approval_counts.columns = [
    "Loan Status",
    "Count"
]

fig = px.bar(
    approval_counts,
    x="Loan Status",
    y="Count",
    color="Loan Status",
    title=f"Loan Approval Status for {selected_loan} Loans",
    labels={
        "Count": "Number of Loans"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# -------------------- LOAN APPROVAL ANALYSIS --------------------
st.markdown(
    """
<h2 style="
font-size:38px;
font-weight:800;
background: linear-gradient(to right, #C65A1E, #000000);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
">
Loan Approval & Default Analysis
</h2>
""",
    unsafe_allow_html=True
)

data = df.copy()

data["Loan_Approved"] = data["loan_status"].apply(
    lambda x: "Yes" if x == 1 else "No"
)

data["Defaulted"] = data["loan_percent_income"].apply(
    lambda x: "Yes" if x > 0.3 else "No"
)

data["Credit_Score"] = data["person_income"]

df_sample = data.copy()

loan = st.selectbox(
    "Loan Status",
    ["All", "Approved", "Rejected"],
    key="loan_box"
)

default = st.selectbox(
    "Default Status",
    ["All", "Yes", "No"],
    disabled=(loan == "Rejected"),
    key="default_box"
)

if loan != "All":
    df_sample = df_sample[
        df_sample["Loan_Approved"]
        == ("Yes" if loan == "Approved" else "No")
    ]

if loan != "Rejected":
    if default != "All":
        df_sample = df_sample[
            df_sample["Defaulted"] == default
        ]

st.dataframe(df_sample)

fig = px.histogram(
    df_sample,
    x="Credit_Score",
    color="Loan_Approved",
    nbins=10,
    title="Credit Score Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -------------------- VISUALIZATIONS --------------------



# BAR CHART
st.markdown(
    "<h3 style='color:#7F1D1D; font-size:26px;'>📊 Loan Intent Count (Bar Chart)</h3>",
    unsafe_allow_html=True
)

counts = df["loan_intent"].value_counts()

fig2, ax2 = plt.subplots(figsize=(8, 5))

ax2.bar(
    counts.index,
    counts.values,
    color="#FCA5A5"
)

ax2.set_title("Loan Intent Count")
ax2.set_xlabel("Loan Intent")
ax2.set_ylabel("Count")

plt.xticks(rotation=45)

st.pyplot(fig2)

# PIE CHART
st.markdown(
    "<h3 style='color:#1B4769; font-size:26px;'>📊 Home Ownership Distribution (Pie Chart)</h3>",
    unsafe_allow_html=True
)

home_counts = (
    df["person_home_ownership"]
    .value_counts()
)

colors = [
    "#1B4769",
    "#2563EB",
    "#3B82F6",
    "#60A5FA",
    "#93C5FD"
]

fig3, ax3 = plt.subplots()

ax3.pie(
    home_counts,
    labels=home_counts.index,
    autopct="%1.1f%%",
    colors=colors
)

ax3.set_title(
    "Home Ownership Distribution"
)

st.pyplot(fig3)

# SCATTER PLOT
st.markdown(
    "<h3 style='color:#2c4f31; font-size:26px;'>📊 Income vs Loan Amount (Scatter Plot)</h3>",
    unsafe_allow_html=True
)

fig4, ax4 = plt.subplots()

ax4.scatter(
    df["person_income"],
    df["loan_amnt"],
    color="#7B9C74"
)

ax4.set_title(
    "Income vs Loan Amount"
)

ax4.set_xlabel("Income")
ax4.set_ylabel("Loan Amount")

st.pyplot(fig4)

st.subheader(
    "🔥 Correlation Heatmap"
)

numeric_df = df.select_dtypes(
    include="number"
)

fig5, ax5 = plt.subplots(
    figsize=(8,5)
)

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="Blues",
    ax=ax5
)

st.pyplot(fig5)

# -------------------- FOOTER --------------------
st.markdown("---")

st.markdown(
    """
    <center>
    <h4>📈 Credit Risk Analysis Dashboard | Data Analytics Project</h4>
    </center>
    """,
    unsafe_allow_html=True
)

# -------------------- CLOSE CONNECTION --------------------
conn.close()

st.subheader(
    "📝 Conclusion"
)

st.success("""
This Credit Risk Analysis Dashboard
helps analyze customer loan behavior,
income patterns, approval trends,
and financial risk using data
analytics and visualization.
""")

st.subheader(
    "🛠 Technologies Used"
)

st.write("✅ Python")
st.write("✅ Streamlit")
st.write("✅ MySQL")
st.write("✅ SQL")
st.write("✅ Pandas")
st.write("✅ Matplotlib")
st.write("✅ Plotly")
st.write("✅ Data Analytics")