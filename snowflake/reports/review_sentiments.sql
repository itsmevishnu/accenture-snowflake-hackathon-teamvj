use ecobite_db.intermediate;
create or replace table ecobite_db.mart.fact_sentiments as (
with sentiments as (
    select 
    review_id,
    snowflake.cortex.sentiment(review_text) as sentiment_score
    from ecobite_db.intermediate.inter_reviews
)
select 
review_id,
case 
    when sentiment_score >0.3 then 'Positive'
    when sentiment_score < -0.3 then 'Negative'
    when sentiment_score between -0.3 and 0.3 then 'Neutral'
end as sentiment
from sentiments
);
