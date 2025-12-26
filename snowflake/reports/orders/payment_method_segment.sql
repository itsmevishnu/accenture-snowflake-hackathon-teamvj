use ecobite_db.mart;

create or replace table ecobite_db.mart.fact_payment_method_segment as
with payment_counts as (
    select
        payment_method,
        count(*) as order_count
    from ecobite_db.intermediate.echobite_order
    where payment_method is not null
    group by payment_method
),
total_orders as (
    select
        sum(order_count) as total_order_count
    from payment_counts
)
select
    p.payment_method,
    p.order_count,
    round(p.order_count / t.total_order_count * 100, 2) as order_percentage
from payment_counts p
cross join total_orders t
order by p.order_count desc;

select * 
from ecobite_db.mart.fact_payment_method_segment;


