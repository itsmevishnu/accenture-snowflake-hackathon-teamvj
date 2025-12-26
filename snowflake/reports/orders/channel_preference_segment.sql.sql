use ecobite_db.mart;

create or replace table ecobite_db.mart.fact_channel_preference_segment as
select
    preferred_channel,
    count(customer_id) as customer_count,
    round(avg(email_open_rate), 3) as avg_email_open_rate,
    round(avg(case when push_opt_in then 1 else 0 end), 3) as push_opt_in_rate
from ecobite_db.intermediate.echobite_c360
where preferred_channel is not null
group by preferred_channel
order by customer_count desc;

select * from ecobite_db.mart.fact_channel_preference_segment;


