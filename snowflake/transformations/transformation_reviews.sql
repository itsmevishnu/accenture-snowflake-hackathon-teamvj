use ecobite_db.staging;

create or replace table ecobite_db.intermediate.inter_reviews as(
select 
    review_id,
    review_text,
    timestamp,
    language
from ecobite_db.staging.stg_reviews
);
