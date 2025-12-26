--  create training model
use ecobite_db.intermediate;

create
or replace snowflake.ml.forecast sales_forecast_model(
    input_data => table(ecobite_db.intermediate.inter_training),
    timestamp_colname => 'order_date',
    target_colname => 'sales_amount'
);


-- call sales_forecast_model!show_evaluation_metrics()

create or replace table ecobite_db.mart.fact_forecast_sales as(
    select 
        cast(ts as date) as order_date,
        forecast,
        lower_bound,
        upper_bound
        from table(
          sales_forecast_model!forecast(
            forecasting_periods => 30  -- next 30 days
          )
        )
)
