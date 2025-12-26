use ecobite_db.mart;

create or replace table ecobite_db.mart.fact_daypart_segment as
select
    order_channel,

    case
        when extract(hour from order_ts) between 6  and 11 then 'morning'
        when extract(hour from order_ts) between 12 and 17 then 'afternoon'
        when extract(hour from order_ts) between 18 and 23 then 'evening'
        else 'night'
    end as daypart,

    count(order_id) as orders_count,
    sum(total_effective_usd) as total_revenue
from ecobite_db.intermediate.echobite_order
group by
    order_channel,
    daypart
order by
    order_channel,
    daypart;
    select * from fact_daypart_segment;


