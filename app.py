import streamlit as st
import pandas as pd
import plotly.express as px
# Page Configuration 
st.set_page_config(
    page_title="Electricity Consumption Dashboard",
    page_icon="⚡",
    layout="wide"
)
# Custom Website Styling

# DARK DASHBOARD STYLING
st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background-color: #101522;
    color: #F1F5F9;
}

/* MAIN CONTENT SPACING */

.block-container {
    max-width: 1400px;
    padding-left: 2rem;
    padding-right: 2rem;
    padding-top: 2rem;
}
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #151D2E;
    border-right: 1px solid #293449;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

/* SIDEBAR HEADINGS */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #22D3EE;
}

/* MAIN HEADINGS */
h1 {
    color: #FFFFFF !important;
    font-weight: 750 !important;
}

h2, h3 {
    color: #E2E8F0 !important;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background: #1B2335;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #344158;
    box-shadow: 0 4px 12px rgba(0,0,0,0.18);
}

[data-testid="stMetricLabel"] {
    color: #A5B4FC !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

/* CHART CONTAINERS */
[data-testid="stPlotlyChart"],
[data-testid="stVegaLiteChart"],
[data-testid="stArrowVegaLiteChart"] {
    background: #1B2335;
    padding: 12px;
    border-radius: 14px;
    border: 1px solid #344158;
}

/* DATA TABLE */
[data-testid="stDataFrame"] {
    border: 1px solid #344158;
    border-radius: 12px;
}

/* BUTTONS */
.stButton button {
    background: #8B5CF6;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton button:hover {
    background: #7C3AED;
    color: white;
    border: 1px solid #A78BFA;
}

/* INPUT FIELDS */
.stSelectbox div[data-baseweb="select"],
.stDateInput div[data-baseweb="input"] {
    background-color: #1B2335;
    border-radius: 8px;
}

/* DIVIDERS */
hr {
    border-color: #344158 !important;
}

/* CAPTIONS */
[data-testid="stCaptionContainer"] {
    color: #94A3B8;
}

</style>
/* Professional Metric Cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 22px 20px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
    transition: all 0.3s ease;
}

/* Metric Labels */
div[data-testid="stMetricLabel"] {
    color: #64748B;
    font-size: 14px;
    font-weight: 600;
}

/* Metric Values */
div[data-testid="stMetricValue"] {
    color: #1E3A8A;
    font-size: 27px;
    font-weight: 700;
}

/* Space between metric cards */
div[data-testid="stHorizontalBlock"] {
    gap: 18px;
}
<style>

/* Main Background */
.stApp {
    background-color: #F3F6FA;
}

/* Main Content Spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Sidebar Background */
[data-testid="stSidebar"] {
    background-color: #142B45;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* Sidebar Divider */
[data-testid="stSidebar"] hr {
    border-color: #456078;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE5EF;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 2px 6px rgba(20, 43, 69, 0.06);
}

/* Section Headings */
h2, h3 {
    color: #142B45;
    font-weight: 700;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #DCE5EF;
    border-radius: 10px;
}

/* Buttons */
.stButton button {
    background-color: #087E8B;
    color: white;
    border-radius: 8px;
    border: none;
}

/* Links and Accent */
a {
    color: #087E8B;
}

</style>
""", unsafe_allow_html=True)
# Dashboard Title
# Custom Dashboard Header
st.markdown("""
<div style="
background: linear-gradient(135deg, #DCEEFF, #B8D8F0) !important;
    border-radius: 15px;
    margin-bottom: 25px;
">
    <h1 style="color: white; margin: 0;">
        ⚡ Electricity Consumption Dashboard
    </h1>
    <p style="color: #DCEFF2; margin-top: 10px; margin-bottom: 0;">
        Monitor, explore, and analyze electricity consumption patterns
        across three different zones.
    </p>
</div>
""", unsafe_allow_html=True)
# Professional Sidebar
st.sidebar.markdown("""
    <div style="
        background-color: #142B45;
        padding: 20px;
        border-radius: 12px;
        color: white;
        text-align: center;
    ">
        <h2>⚡ Electricity</h2>
        <p>Consumption Dashboard</p>
    </div>
""", unsafe_allow_html=True)

st.sidebar.write("")
st.sidebar.markdown("### 📊 Dashboard Menu")
st.sidebar.caption("Monitor and analyze electricity usage.")

st.sidebar.divider()

# Load Dataset
df = pd.read_csv("data/powerconsumption (2).csv")
# Convert Datetime column
df["Datetime"] = pd.to_datetime(df["Datetime"])

# Date Filter
st.sidebar.header("Filter by Date")

start_date = st.sidebar.date_input(
    "Start Date",
    df["Datetime"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    df["Datetime"].max().date()
)

# Filter dataset
filtered_df = df[
    (df["Datetime"].dt.date >= start_date) &
    (df["Datetime"].dt.date <= end_date)
]

# Electricity Consumption Overview
st.subheader("Electricity Consumption Overview")

# Calculate average consumption
zone1_avg = df["PowerConsumption_Zone1"].mean()
zone2_avg = filtered_df["PowerConsumption_Zone2"].mean()
zone3_avg = filtered_df["PowerConsumption_Zone3"].mean()

# Professional Overview Cards
st.markdown("""
<style>
/* NEW POPPINS FONT AND TEXT COLORS */
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Poppins', sans-serif !important;
    color: #263445 !important;
}
div[data-testid="stMetric"] {
    background-color: white;
    padding: 22px 18px;
    border-radius: 12px;
    border-left: 5px solid #1F5B91;
    box-shadow: 0 3px 10px rgba(20,43,69,0.10);
}

div[data-testid="stMetricLabel"] {
    color: #64748B;
    font-size: 15px;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #142B45;
    font-size: 27px;
    font-weight: bold;
}
/* FIX DASHBOARD TEXT VISIBILITY */
.stApp,
.stApp p,
.stApp span,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3,
.stMarkdown,
[data-testid="stMetricLabel"] {
    color: #263445 !important;
}

/* Metric Values */
[data-testid="stMetricValue"] {
    color: #087E8B !important;
}

/* Section Headings */
h2, h3 {
    color: #142B45 !important;
}

/* Keep Sidebar Text White */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📊 Total Records", f"{len(filtered_df):,}")

with col2:
    st.metric("🔵 Zone 1 Average", f"{zone1_avg:,.2f}")

with col3:
    st.metric("🟢 Zone 2 Average", f"{zone2_avg:,.2f}")

with col4:
    st.metric("🟠 Zone 3 Average", f"{zone3_avg:,.2f}")

# Dataset Preview
st.subheader("Raw Dataset Preview")
st.dataframe(
    df.head(10),
    use_container_width=True,
    hide_index=True
)
# Dataset Information
st.subheader("Dataset Columns")

st.dataframe(
    df.head(10),
    use_container_width=True
)

info_col1, info_col2 = st.columns(2)

with info_col1:
    st.metric("Total Rows", f"{len(df):,}")

with info_col2:
    st.metric("Total Columns", len(df.columns))



# Electricity Consumption Trends
st.subheader("Electricity Consumption Trends")

# Select the columns needed for the graph
chart_data = filtered_df[
    ["Datetime",
     "PowerConsumption_Zone1",
     "PowerConsumption_Zone2",
     "PowerConsumption_Zone3"]
]

# Set Datetime as the chart index
chart_data = chart_data.set_index("Datetime")

# Display line chart
# Select Electricity Zones
st.subheader("Select Zones to Compare")

available_zones = [
    "PowerConsumption_Zone1",
    "PowerConsumption_Zone2",
    "PowerConsumption_Zone3"
]

selected_zones = st.multiselect(
    "Choose electricity zones:",
    options=available_zones,
    default=available_zones
)

# Display selected zones
if selected_zones:
    fig = px.line(
        chart_data[selected_zones],
        x=chart_data.index,
        y=selected_zones,
        color_discrete_sequence=[
            "#2563EB",
            "#06B6D4",
            "#F59E0B"
        ],
        labels={
            "value": "Electricity Consumption",
            "index": "Date",
            "variable": "Electricity Zone"
        }
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(
            family="Arial",
            size=12,
            color="#334155"
        ),
        legend_title_text="Electricity Zones",
        margin=dict(l=20, r=20, t=30, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Please select at least one zone.")
# Average Consumption Comparison
st.subheader("Zone Comparison")

average_data = pd.DataFrame({
    "Zone": ["Zone 1", "Zone 2", "Zone 3"],
    "Average Consumption": [
        zone1_avg,
        zone2_avg,
        zone3_avg
    ]
})

fig = px.bar(
    average_data,
    x="Zone",
    y="Average Consumption",
    color="Zone",
    color_discrete_map={
        "Zone 1": "#2563EB",
        "Zone 2": "#06B6D4",
        "Zone 3": "#F59E0B"
    },
    text_auto=".2f"
)

fig.update_layout(
    title="Average Electricity Consumption by Zone",
    plot_bgcolor="white",
    paper_bgcolor="white",
    font=dict(
        family="Arial",
        size=12,
        color="#334155"
    ),
    showlegend=False,
    xaxis_title="Electricity Zones",
    yaxis_title="Average Consumption",
    margin=dict(l=20, r=20, t=60, b=20)
)

st.plotly_chart(fig, use_container_width=True)
# Consumption Analysis
st.subheader("Consumption Analysis")

# Compare the average consumption of each zone
zone_averages = {
    "Zone 1": zone1_avg,
    "Zone 2": zone2_avg,
    "Zone 3": zone3_avg
}

highest_zone = max(zone_averages, key=zone_averages.get)
lowest_zone = min(zone_averages, key=zone_averages.get)

overall_average = (
    zone1_avg + zone2_avg + zone3_avg
) / 3

# Display analysis
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Highest Average", highest_zone)

with col2:
    st.metric("Lowest Average", lowest_zone)

with col3:
    st.metric("Overall Average", f"{overall_average:,.2f}")
    # Monthly Electricity Consumption Analysis
st.subheader("Monthly Electricity Consumption Analysis")

# Extract month from the date
monthly_df = filtered_df.copy()
monthly_df["Month"] = monthly_df["Datetime"].dt.to_period("M").astype(str)

# Calculate monthly average consumption
monthly_avg = monthly_df.groupby("Month")[
    [
        "PowerConsumption_Zone1",
        "PowerConsumption_Zone2",
        "PowerConsumption_Zone3"
    ]
].mean()

# Display monthly consumption chart
st.line_chart(
    chart_data[selected_zones],
    height=450,
    use_container_width=True
)
# Footer
st.markdown("""
<style>
.dashboard-title,
.dashboard-title {
    background: linear-gradient(135deg, #DCEEFF, #B8D8F0) !important;
    color: #17324D !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 700 !important;
}
.footer {
    text-align: center;
    padding: 20px;
    margin-top: 40px;
    color: #64748b;
    font-size: 13px;
    border-top: 1px solid #e2e8f0;
}
</style>

<div class="footer">
    ⚡ Electricity Consumption Dashboard |
    Data Analytics Project | 2026
    <br>
    Monitor • Analyze • Optimize Energy Usage
</div>
""", unsafe_allow_html=True)