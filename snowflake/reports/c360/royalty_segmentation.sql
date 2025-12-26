use ecobite_db.intermediate;
create
or replace table ecobite_db.mart.fact_royalty_segment as (
    select
        loyalty_tier,
        count(*) as customer_count,
        round((count(*) * 100.0) / sum(count(*)) over(), 2) as pct_customers,
        sum(monetary_12m_usd) as total_re,
        sum(monetary_12m_usd) as total_revenue,
        round(
            (sum(monetary_12m_usd) * 100.0) / sum(sum(monetary_12m_usd)) over(),
            2
        ) as pct_revenue
    from
        ecobite_db.intermediate.inter_c360
    group by
        loyalty_tier
);
