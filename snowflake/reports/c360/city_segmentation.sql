use ecobite_db.intermediate;

create or replace table ecobite_db.mart.fact_state_segment as(
    select
    state_name,
    state_code,
    count(*) as total_customers,
    sum(monetary_12m_usd) as total_revenue,
from
    ecobite_db.intermediate.inter_c360
group by
    state_name, state_code
);
