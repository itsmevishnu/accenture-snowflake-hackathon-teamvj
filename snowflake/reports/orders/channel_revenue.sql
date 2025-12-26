use ecobite_db.mart;

create or replace table ecobite_db.mart.fact_channel_revenue as
with channel_revenue as (
    select
        order_channel,
        sum(total_effective_usd) as total_revenue
    from ecobite_db.intermediate.echobite_order
    group by order_channel
),
total_revenue as (
    select
        sum(total_revenue) as overall_revenue
    from channel_revenue
)
select
    c.order_channel,
    c.total_revenue,
    round(c.total_revenue / t.overall_revenue * 100, 2) as revenue_percentage
from channel_revenue c
cross join total_revenue t;

select * from fact_channel_revenue;


