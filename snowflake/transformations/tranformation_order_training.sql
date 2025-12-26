create or replace table ecobite_db.intermediate.inter_training as(
    select order_date,
    sum(total_usd) as sales_amount,
    from ecobite_db.intermediate.inter_orders
    group by order_date
);