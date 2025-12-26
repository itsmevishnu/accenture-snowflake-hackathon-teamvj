-- Applying Governance rules
-- Customer 360 table contain many values, Some them can be removed.
-- The following can be removed to follow the data integrity and avoid
-- PII values and unecessary values for our calculations
create or replace table ecobite_db.intermediate.inter_c360 as (
select 
customer_id,
email_sha256,
city,
state_name,
state_code,
marketing_opt_in,
push_opt_in,
recency_days,
frequency_12m,
monetary_12m_usd,
loyalty_tier,
ltv_usd,
product_affinity_score,
product_affinity_top,
email_click_rate,
email_open_rate,
web_sessions_30d,
app_sessions_30d,
churn_risk_score
from ecobite_db.staging.stg_c360
);