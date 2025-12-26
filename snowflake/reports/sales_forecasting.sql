select 
cast(ts as date) as order_date,
forecast,
lower_bound,
upper_bound
from table(
  sales_forecast_model!forecast(
    forecasting_periods => 30  -- next 30 days
  )
);
