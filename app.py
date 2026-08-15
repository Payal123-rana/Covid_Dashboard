import streamlit as st
from data_loader import load_data
import plotly.express as px
import plotly.graph_objects as go


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="COVID-19 Dashboard",
    page_icon="🦠",
    layout="wide"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #6B7280;
        font-size: 18px;
        margin-bottom: 30px;
    }

    div[data-testid="stMetric"] {
        background: linear-gradient(
            135deg,
            #f8fafc,
            #eef2ff
        );
        padding: 18px;
        border-radius: 15px;
        border: 1px solid #e2e8f0;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
    }

    div[data-testid="stMetricLabel"] {
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        font-size: 28px;
        font-weight: 700;
    }

    .section-title {
        font-size: 25px;
        font-weight: 650;
        margin-top: 20px;
        margin-bottom: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# TITLE
# ============================================================

st.markdown(
    '<div class="main-title">🦠 COVID-19 Global Time Series Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Global COVID-19 trends, cases, deaths and country comparisons</div>',
    unsafe_allow_html=True
)


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data(ttl=21600)
def get_data():
    return load_data()


df = get_data()


# ============================================================
# FILTERS
# ============================================================

st.markdown(
    '<div class="section-title">🔎 Filters</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)


with col1:

    countries_list = sorted(
        df["location"].dropna().unique()
    )

    selected_country = st.selectbox(
        "🌍 Select Country",
        countries_list
    )


with col2:

    min_date = df["date"].min().date()
    max_date = df["date"].max().date()

    start_date = st.date_input(
        "📅 Start Date",
        min_date,
        min_value=min_date,
        max_value=max_date
    )


with col3:

    end_date = st.date_input(
        "📅 End Date",
        max_date,
        min_value=min_date,
        max_value=max_date
    )


# ============================================================
# FILTER DATA
# ============================================================

filtered_df = df[
    (df["location"] == selected_country)
    & (df["date"].dt.date >= start_date)
    & (df["date"].dt.date <= end_date)
].copy()

filtered_df = filtered_df.sort_values("date")


st.write("---")


# ============================================================
# GLOBAL KPI CALCULATIONS
# ============================================================

latest_data = (
    df.dropna(
        subset=["total_cases", "total_deaths"]
    )
    .sort_values(["location", "date"])
    .groupby("location")
    .tail(1)
)


latest_date = latest_data["date"].max()

total_cases = latest_data["total_cases"].sum()

total_deaths = latest_data["total_deaths"].sum()

countries = latest_data["location"].nunique()

case_fatality_rate = (
    total_deaths / total_cases * 100
    if total_cases > 0
    else 0
)


# ============================================================
# KPI CARDS
# ============================================================

col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "🌍 Total Cases",
        f"{total_cases:,.0f}"
    )


with col2:

    st.metric(
        "💀 Total Deaths",
        f"{total_deaths:,.0f}"
    )


with col3:

    st.metric(
        "📊 Case Fatality Rate",
        f"{case_fatality_rate:.2f}%"
    )


with col4:

    st.metric(
        "🌎 Countries",
        f"{countries}"
    )


st.write("---")

st.caption(
    f"📅 Latest data available: {latest_date.date()}"
)


# ============================================================
# 1. DAILY NEW CASES
# ============================================================

st.markdown(
    f'<div class="section-title">📈 Daily New Cases — {selected_country}</div>',
    unsafe_allow_html=True
)


fig_cases = px.line(
    filtered_df,
    x="date",
    y="new_cases",
    title=f"Daily New COVID-19 Cases in {selected_country}",
    labels={
        "date": "Date",
        "new_cases": "New Cases"
    }
)


fig_cases.update_traces(
    line=dict(
        width=3,
        color="#2563EB"
    )
)


fig_cases.update_layout(
    hovermode="x unified",
    height=450,
    plot_bgcolor="#F8FAFC",
    paper_bgcolor="white",
    title_font=dict(size=20)
)


st.plotly_chart(
    fig_cases,
    use_container_width=True
)


# ============================================================
# 2. 7-DAY MOVING AVERAGE
# ============================================================

st.markdown(
    f'<div class="section-title">📊 7-Day Moving Average — {selected_country}</div>',
    unsafe_allow_html=True
)


chart_df = filtered_df[
    ["date", "new_cases"]
].copy()


chart_df["7_day_average"] = (
    chart_df["new_cases"]
    .rolling(
        7,
        min_periods=1
    )
    .mean()
)


fig_average = go.Figure()


fig_average.add_trace(
    go.Scatter(
        x=chart_df["date"],
        y=chart_df["new_cases"],
        mode="lines",
        name="Daily Cases",
        line=dict(
            color="#93C5FD",
            width=2
        ),
        opacity=0.7
    )
)


fig_average.add_trace(
    go.Scatter(
        x=chart_df["date"],
        y=chart_df["7_day_average"],
        mode="lines",
        name="7-Day Average",
        line=dict(
            color="#7C3AED",
            width=4
        )
    )
)


fig_average.update_layout(
    title=(
        f"COVID-19 Cases and 7-Day Moving Average — "
        f"{selected_country}"
    ),
    xaxis_title="Date",
    yaxis_title="Cases",
    hovermode="x unified",
    height=450,
    plot_bgcolor="#F8FAFC",
    paper_bgcolor="white",
    title_font=dict(size=20)
)


st.plotly_chart(
    fig_average,
    use_container_width=True
)


# ============================================================
# 3. DAILY NEW DEATHS
# ============================================================

st.markdown(
    f'<div class="section-title">📉 Daily New Deaths — {selected_country}</div>',
    unsafe_allow_html=True
)


fig_deaths = px.bar(
    filtered_df,
    x="date",
    y="new_deaths",
    title=f"Daily New COVID-19 Deaths in {selected_country}",
    labels={
        "date": "Date",
        "new_deaths": "New Deaths"
    }
)


fig_deaths.update_traces(
    marker_color="#EF4444"
)


fig_deaths.update_layout(
    hovermode="x unified",
    height=450,
    plot_bgcolor="#FFF7F7",
    paper_bgcolor="white",
    title_font=dict(size=20)
)


st.plotly_chart(
    fig_deaths,
    use_container_width=True
)


# ============================================================
# 4. TOP 10 COUNTRIES BY TOTAL CASES
# ============================================================

st.markdown(
    '<div class="section-title">🌍 Top 10 Countries by Total Cases</div>',
    unsafe_allow_html=True
)


top_cases = (
    latest_data[
        ["location", "total_cases"]
    ]
    .sort_values(
        "total_cases",
        ascending=False
    )
    .head(10)
)


fig_top_cases = px.bar(
    top_cases.sort_values("total_cases"),
    x="total_cases",
    y="location",
    orientation="h",
    title="Top 10 Countries by Total COVID-19 Cases",
    labels={
        "total_cases": "Total Cases",
        "location": "Country"
    }
)


fig_top_cases.update_traces(
    marker_color="#14B8A6"
)


fig_top_cases.update_layout(
    height=500,
    hovermode="y",
    plot_bgcolor="#F0FDFA",
    paper_bgcolor="white",
    title_font=dict(size=20)
)


st.plotly_chart(
    fig_top_cases,
    use_container_width=True
)


# ============================================================
# 5. TOP 10 COUNTRIES BY TOTAL DEATHS
# ============================================================

st.markdown(
    '<div class="section-title">💀 Top 10 Countries by Total Deaths</div>',
    unsafe_allow_html=True
)


top_deaths = (
    latest_data[
        ["location", "total_deaths"]
    ]
    .sort_values(
        "total_deaths",
        ascending=False
    )
    .head(10)
)


fig_top_deaths = px.bar(
    top_deaths.sort_values("total_deaths"),
    x="total_deaths",
    y="location",
    orientation="h",
    title="Top 10 Countries by Total COVID-19 Deaths",
    labels={
        "total_deaths": "Total Deaths",
        "location": "Country"
    }
)


fig_top_deaths.update_traces(
    marker_color="#F97316"
)


fig_top_deaths.update_layout(
    height=500,
    hovermode="y",
    plot_bgcolor="#FFF7ED",
    paper_bgcolor="white",
    title_font=dict(size=20)
)


st.plotly_chart(
    fig_top_deaths,
    use_container_width=True
)


# ============================================================
# 6. COUNTRY COMPARISON
# ============================================================

st.markdown(
    '<div class="section-title">🌍 Compare Countries</div>',
    unsafe_allow_html=True
)


comparison_countries = st.multiselect(
    "Select Countries to Compare",
    countries_list,
    default=[
        "India",
        "United States",
        "Brazil"
    ]
)


comparison_data = latest_data[
    latest_data["location"].isin(
        comparison_countries
    )
][
    ["location", "total_cases"]
].copy()


comparison_data = comparison_data.sort_values(
    "total_cases",
    ascending=True
)


if len(comparison_data) > 0:

    fig_comparison = px.bar(
        comparison_data,
        x="total_cases",
        y="location",
        orientation="h",
        title="Total COVID-19 Cases by Selected Countries",
        labels={
            "total_cases": "Total Cases",
            "location": "Country"
        }
    )


    fig_comparison.update_traces(
        marker_color="#8B5CF6"
    )


    fig_comparison.update_layout(
        height=500,
        plot_bgcolor="#F5F3FF",
        paper_bgcolor="white",
        title_font=dict(size=20)
    )


    st.plotly_chart(
        fig_comparison,
        use_container_width=True
    )

else:

    st.info(
        "Please select at least one country to compare."
    )


# ============================================================
# 7. AUTOMATIC INSIGHTS
# ============================================================

st.markdown(
    f'<div class="section-title">🔎 Key Insights — {selected_country}</div>',
    unsafe_allow_html=True
)


if len(filtered_df) > 0:

    # --------------------------------------------------------
    # PEAK DAILY CASES
    # --------------------------------------------------------

    peak_cases_row = filtered_df.loc[
        filtered_df["new_cases"].idxmax()
    ]

    peak_cases = peak_cases_row["new_cases"]

    peak_cases_date = peak_cases_row["date"]


    # --------------------------------------------------------
    # PEAK DAILY DEATHS
    # --------------------------------------------------------

    peak_deaths_row = filtered_df.loc[
        filtered_df["new_deaths"].idxmax()
    ]

    peak_deaths = peak_deaths_row["new_deaths"]

    peak_deaths_date = peak_deaths_row["date"]


    # --------------------------------------------------------
    # SELECTED COUNTRY LATEST DATA
    # --------------------------------------------------------

    country_data = (
        df[
            df["location"] == selected_country
        ]
        .dropna(
            subset=[
                "total_cases",
                "total_deaths"
            ]
        )
        .sort_values("date")
    )


    if len(country_data) > 0:

        country_latest = country_data.iloc[-1]

        country_total_cases = country_latest["total_cases"]

        country_total_deaths = country_latest["total_deaths"]


        # ----------------------------------------------------
        # COUNTRY CASE FATALITY RATE
        # ----------------------------------------------------

        country_cfr = (
            country_total_deaths
            / country_total_cases
            * 100
            if country_total_cases > 0
            else 0
        )


        # ====================================================
        # INSIGHT CARDS
        # ====================================================

        insight_col1, insight_col2 = st.columns(2)


        with insight_col1:

            st.info(
                f"""
                📈 **Peak Daily Cases**

                ### {peak_cases:,.0f}

                📅 Date: **{peak_cases_date.date()}**
                """
            )


        with insight_col2:

            st.error(
                f"""
                💀 **Peak Daily Deaths**

                ### {peak_deaths:,.0f}

                📅 Date: **{peak_deaths_date.date()}**
                """
            )


        insight_col3, insight_col4 = st.columns(2)


        with insight_col3:

            st.success(
                f"""
                🦠 **Total Cases — {selected_country}**

                ### {country_total_cases:,.0f}
                """
            )


        with insight_col4:

            st.warning(
                f"""
                ⚰️ **Total Deaths — {selected_country}**

                ### {country_total_deaths:,.0f}

                Case Fatality Rate: **{country_cfr:.2f}%**
                """
            )


        # ====================================================
        # TEXT SUMMARY
        # ====================================================

        st.markdown("### 📝 Summary")


        st.write(
            f"""
            **{selected_country}** recorded its highest number
            of daily COVID-19 cases on **{peak_cases_date.date()}**,
            with **{peak_cases:,.0f} new cases**.

            The highest number of daily deaths was recorded on
            **{peak_deaths_date.date()}**, with
            **{peak_deaths:,.0f} deaths**.

            Overall, the country has recorded approximately
            **{country_total_cases:,.0f} total cases** and
            **{country_total_deaths:,.0f} total deaths**,
            resulting in a case fatality rate of approximately
            **{country_cfr:.2f}%**.
            """
        )

    else:

        st.warning(
            f"No complete case/death data available for {selected_country}."
        )

else:

    st.warning(
        "No data available for the selected country and date range."
    )


# ============================================================
# 8. DOWNLOAD FILTERED DATA
# ============================================================

st.markdown(
    '<div class="section-title">⬇️ Download Data</div>',
    unsafe_allow_html=True
)


download_df = filtered_df.copy()


csv_data = download_df.to_csv(
    index=False
).encode("utf-8")


st.download_button(
    label=f"⬇️ Download {selected_country} Data (CSV)",
    data=csv_data,
    file_name=f"{selected_country}_covid_data.csv",
    mime="text/csv"
)


# ============================================================
# FOOTER
# ============================================================

st.write("---")


st.caption(
    "🦠 COVID-19 Global Time Series Dashboard | "
    "Built with Python, Pandas, Streamlit & Plotly"
)