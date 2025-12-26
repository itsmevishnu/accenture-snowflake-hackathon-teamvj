# Import python packages
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, date
from snowflake.snowpark.context import get_active_session

session = get_active_session()

# Useful functions

def get_dataframe(query):
    df = session.sql(query).to_pandas()
    return df



st.set_page_config(
    page_title="Dash board of EcoBite",
    page_icon="🍊",
    layout="wide"
)

# Making color theme
AMBER = "#FFBF00"
WHITE = "#FFF"
AMBER_PALETTE = ["#CC8F00", "#FFBF00", "#FFD54F", "#FFA500", "#E69500", "#FFC107"]
BG = "#000000"
GRAY = "#333"

# State coordinates
STATE_CENTROIDS = {
    "AL": (32.806671, -86.791130),
    "AK": (61.370716, -152.404419),
    "AZ": (33.729759, -111.431221),
    "AR": (34.969704, -92.373123),
    "CA": (36.116203, -119.681564),
    "CO": (39.059811, -105.311104),
    "CT": (41.597782, -72.755371),
    "DE": (39.318523, -75.507141),
    "FL": (27.766279, -81.686783),
    "GA": (33.040619, -83.643074),
    "HI": (21.094318, -157.498337),
    "ID": (44.240459, -114.478828),
    "IL": (40.349457, -88.986137),
    "IN": (39.849426, -86.258278),
    "IA": (42.011539, -93.210526),
    "KS": (38.526600, -96.726486),
    "KY": (37.668140, -84.670067),
    "LA": (31.169546, -91.867805),
    "ME": (44.693947, -69.381927),
    "MD": (39.063946, -76.802101),
    "MA": (42.230171, -71.530106),
    "MI": (43.326618, -84.536095),
    "MN": (45.694454, -93.900192),
    "MS": (32.741646, -89.678696),
    "MO": (38.456085, -92.288368),
    "MT": (46.921925, -110.454353),
    "NE": (41.125370, -98.268082),
    "NV": (38.313515, -117.055374),
    "NH": (43.452492, -71.563896),
    "NJ": (40.298904, -74.521011),
    "NM": (34.840515, -106.248482),
    "NY": (42.165726, -74.948051),
    "NC": (35.630066, -79.806419),
    "ND": (47.528912, -99.784012),
    "OH": (40.388783, -82.764915),
    "OK": (35.565342, -96.928917),
    "OR": (44.572021, -122.070938),
    "PA": (40.590752, -77.209755),
    "RI": (41.680893, -71.511780),
    "SC": (33.856892, -80.945007),
    "SD": (44.299782, -99.438828),
    "TN": (35.747845, -86.692345),
    "TX": (31.054487, -97.563461),
    "UT": (40.150032, -111.862434),
    "VT": (44.045876, -72.710686),
    "VA": (37.769337, -78.169968),
    "WA": (47.400902, -121.490494),
    "WV": (38.491226, -80.954453),
    "WI": (44.268543, -89.616508),
    "WY": (42.755966, -107.302490),
    "DC": (38.9072, -77.0369),
    # Add PR, GU etc. if present in your data
}



# Adding css

st.markdown(f"""

<style>
  .stApp {{ background-color: {BG}; }}
  h1, h2, h3, h4, h5, h6, p, div, label {{ color: {WHITE}; }}
  /* Box style */
  .eco-box {{
      border: 1.75px solid {AMBER};
      border-radius: 12px;
      padding: 16px 18px;
      margin-bottom: 18px;
      background: rgba(255, 255, 255, 0.02);
    }}
  .eco-subtitle {{
      font-size: 0.95rem; 
      font-weight: 700;
      margin-bottom: 8px;
      color: {WHITE};
    }}
  .eco-desc {{
      font-size: 0.88rem; 
      margin-bottom: 12px;
      color: {WHITE};
      opacity: 0.95;
    }}
  .eco-wrap + div {{
    border: 2px solid #FFD54F;
    border-radius: 12px;
    padding: 16px 18px;
    margin-bottom: 18px;
    background: rgba(255,255,255,0.03);
  }}

</style>
""", unsafe_allow_html=True)

# Quries
rfm_query = """
select 
    rfm_segment as segments, 
    count(distinct customer_id) as customers, 
    avg(monetary_12m_usd) as revenue
from ecobite_db.mart.fact_rfm_segment
group by rfm_segment;
"""

loyalty_query = """
select 
    loyalty_tier as loyalty,
    customer_count as customers
from ecobite_db.mart.fact_royalty_segment;
"""

location_query = """
select 
    state_name as state,
    state_code as code,
    total_customers as customers
from ecobite_db.mart.fact_state_segment;
"""

engagement_query = """
select
    email_open_rate,
    email_click_rate,
    engagement_score,
    total_session
from ecobite_db.mart.fact_activity;
"""

forecast_query = """
select 
    order_date as date,
    forecast as sales_amount
from ecobite_db.mart.fact_forecast_sales;
"""

sentiment_query = """
select 
    sentiment,
    count(review_id) as reviews 
from ecobite_db.mart.fact_sentiments
group by sentiment;
"""

# Dataframe
rfm_segment_df = get_dataframe(rfm_query)
loyalty_segment_df = get_dataframe(loyalty_query)
location_segment_df = get_dataframe(location_query)
engagement_segment_df = get_dataframe(engagement_query)
forecast_df = get_dataframe(forecast_query)
sentiment_df = get_dataframe(sentiment_query)


# Visualization
# 1. RFM segment
fig_rfm = px.scatter(
    rfm_segment_df,
    x="SEGMENTS",
    y="REVENUE",
    size="CUSTOMERS",
    color="SEGMENTS",
    color_discrete_sequence=AMBER_PALETTE,
    hover_data={"CUSTOMERS": True, 
                "REVENUE": ":,.2f"},
    labels={
        "SEGMENTS":"Segment Name",
        "REVENUE": "Total Revenue",
        "CUSTOMERS": "Customers",
    }
)

fig_rfm.update_traces(marker=dict(line=dict(width=1, color="#333")))

fig_rfm.update_layout(
    paper_bgcolor=BG,
    plot_bgcolor=BG,
    font=dict(color=WHITE),
    xaxis=dict(title="RFM Segment", gridcolor=GRAY),
    yaxis=dict(title="Revenue (USD, 12m)", gridcolor=GRAY),
    margin=dict(l=10, r=10, t=30, b=10),
    legend=dict(font=dict(color=WHITE))
)

# 2. Loyalty segment


fig_loyalty = px.pie(
    loyalty_segment_df,
    names="LOYALTY",         # labels (Bronze, Silver, Gold, Platinum)
    values="CUSTOMERS",      # slice sizes (customer counts)
    color="LOYALTY",         # color by loyalty group
    color_discrete_sequence=AMBER_PALETTE,
    hole=0.35,               # optional donut style (remove if you want a full pie)
    labels={"LOYALTY":"Loyalty",
           "CUSTOMERS": "Customers"}
)
fig_loyalty.update_layout(
    paper_bgcolor=BG,
    plot_bgcolor=BG,
    font=dict(color=WHITE),
    legend=dict(font=dict(color=WHITE))
)

# 3. Location segment

# Build a centroids DataFrame
centroids_df = pd.DataFrame(
    [(code, latlon[0], latlon[1]) for code, latlon in STATE_CENTROIDS.items()],
    columns=["CODE", "lat", "lon"]
)

df = (
    location_segment_df
      .merge(centroids_df, on="CODE", how="inner")
      .copy()
)


max_radius_m = 200000  # 200 km max circle radius for the largest state by CUSTOMERS
max_customers = df["CUSTOMERS"].max()
df["size_m"] = (df["CUSTOMERS"] / max_customers) * max_radius_m
df = df.rename(columns={"STATE": "state", "CUSTOMERS": "customers"})
# 4. Engagement segment

fig_engagement = px.scatter(
    engagement_segment_df,
    x="EMAIL_OPEN_RATE",
    y="EMAIL_CLICK_RATE",
    size="TOTAL_SESSION",
    color="ENGAGEMENT_SCORE",                  # color by app share (0..1)
    color_continuous_scale=AMBER_PALETTE,
    size_max=50,
    hover_data={
        "EMAIL_OPEN_RATE": ":.2f",
        "EMAIL_CLICK_RATE": ":.2f",
        "ENGAGEMENT_SCORE": True,
        "TOTAL_SESSION": True,
    },
    labels={
        "EMAIL_OPEN_RATE": "Email Open Rate",
        "EMAIL_CLICK_RATE": "Email Click Rate",
        "ENGAGEMENT_SCORE": "Engagement Score",
        "TOTAL_SESSION": "Total Sessions (Web+App)"
    }
)

fig_engagement.update_traces(marker=dict(line=dict(width=1, color="#333")))
fig_engagement.update_layout(
    paper_bgcolor=BG,
    plot_bgcolor=BG,
    font=dict(color=WHITE),
    xaxis=dict(gridcolor=GRAY, range=[0, 1], tickformat=".0%", title="Email Open Rate"),
    yaxis=dict(gridcolor=GRAY, range=[0, 1], tickformat=".0%", title="Email Click Rate"),
    margin=dict(l=10, r=10, t=40, b=10),
    coloraxis_colorbar=dict(
        title="Engagment score",
        title_font=dict(color=WHITE),
        tickfont=dict(color=WHITE)
    ),
)

# 5. Forecast

fig_forecast = px.line(
    forecast_df,
    x="DATE",
    y="SALES_AMOUNT",
    markers=True,
    color_discrete_sequence=[AMBER],
    labels={"DATE": "Order Date", 
            "SALES_AMOUNT": "Forecasted Sales Amount"},
)
fig_forecast.update_layout(
    paper_bgcolor=BG,
    plot_bgcolor=BG,
    font=dict(color=WHITE),
    xaxis=dict(title="Order Date", gridcolor=GRAY),
    yaxis=dict(title="Forecasted Sales Amount", gridcolor=GRAY),
    legend=dict(font=dict(color=WHITE))
)

# 6. Sentimental analysis

fig_sentiment = px.bar(
    sentiment_df,
    x="SENTIMENT",
    y="REVIEWS",
    text="REVIEWS",
    color="SENTIMENT",
    color_discrete_sequence=AMBER_PALETTE,
    labels={"SENTIMENT": "Sentiment",
           "REVIEWS": "Number of Reviews"}
)

fig_sentiment.update_traces(textposition="outside")
fig_sentiment.update_layout(
    paper_bgcolor=BG,
    plot_bgcolor=BG,
    font=dict(color=WHITE),
    xaxis=dict(title="Sentiment", gridcolor=GRAY),
    yaxis=dict(title="Reviews", gridcolor=GRAY),
    legend=dict(font=dict(color=WHITE))
)


# header
st.title("EcoBite Insights: Customer Segmentation & Forecasting Dashboard")
st.markdown("""Welcome to the EcoBite Insights Dashboard, your comprehensive
tool for understanding customer behavior and forecasting future trends. 
This dashboard empowers you to make data-driven decisions by analyzing 
customer segments, preferences, and predictive insights to drive sustainable 
growth and innovation."""
)

# two columns
left_col, right_col = st.columns(2)

with left_col.container():
    st.markdown('<div class="echo-box">', unsafe_allow_html=True)
    st.markdown('<div class="eco-subtitle">RFM Segmentation (Recency–Frequency–Monetary</div>', unsafe_allow_html=True)
    st.markdown('<div class="eco-desc"> RFM Segmentation classifies customers into categories like Champions, Loyal, and At-risk based on their purchasing behavior—how recently (Recency), how often (Frequency), and how much (Monetary) they spend.</div>', unsafe_allow_html=True)
    st.plotly_chart(fig_rfm, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)


with right_col.container():
    st.markdown('<div class="echo-box">', unsafe_allow_html=True)
    st.markdown('<div class="eco-subtitle">Loyalty Overview</div>', unsafe_allow_html=True)
    st.markdown('<div class="eco-desc">Group customers into loyalty tiers—Bronze, Silver, Gold, and Platinum—based on their engagement and value.</div>', unsafe_allow_html=True)
    st.plotly_chart(fig_loyalty, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)


with left_col.container():
    st.markdown('<div class="echo-box">', unsafe_allow_html=True)
    st.markdown('<div class="eco-subtitle">Location segmentation</div>', unsafe_allow_html=True)
    st.markdown('<div class="eco-desc"> Segment customers by geographic location (city, state, or region) to tailor marketing strategies and optimize store operations.</div>', unsafe_allow_html=True)
    st.map(
    data=df,
        latitude="lat",
        longitude="lon",
        size="size_m",        # circle radius in meters
        color=AMBER,          # solid color; st.map can also take a color column if you compute one
        zoom=2,
        height=360,
    )
    st.markdown('</div>', unsafe_allow_html=True)


with right_col.container():
    st.markdown('<div class="echo-box">', unsafe_allow_html=True)
    st.markdown('<div class="eco-subtitle">Engagement-Based Segmentation</div>', unsafe_allow_html=True)
    st.markdown('<div class="eco-desc">Open vs. Click rates—bubble size shows total sessions (web+app), and darker amber indicates higher app share.”</div>', unsafe_allow_html=True)
    st.plotly_chart(fig_engagement, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)


with left_col.container():
    st.markdown('<div class="echo-box">', unsafe_allow_html=True)
    st.markdown('<div class="eco-subtitle">Sales forecast</div>', unsafe_allow_html=True)
    st.markdown('<div class="eco-desc"> Forecasting future sales to drive strategic decisions and revenue growth.</div>', unsafe_allow_html=True)
    st.plotly_chart(fig_forecast, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

with right_col.container():
    st.markdown('<div class="echo-box">', unsafe_allow_html=True)
    st.markdown('<div class="eco-subtitle">Review Sentimental Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="eco-desc"> AI-powered insights into customer emotions for better product and service decisions.</div>', unsafe_allow_html=True)
    st.plotly_chart(fig_sentiment, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

    


