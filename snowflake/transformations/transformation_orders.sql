create or replace table ecobite_db.intermediate.inter_orders as (
    select 
        total_usd,
        total_effective_usd,
        order_ts,
        cast(order_ts as date) as order_date,
        order_channel,
        delivery_type, 
        payment_method,
        store_id, 
        subtotal_usd, 
        discount_usd,
        shipping_fee_usd,
        tax_usd,
        refund_usd,
        items_count,
        return_flag,
        order_status
    from ecobite_db.staging.stg_orders
);

