use role accountadmin;

show tasks; -- no tasks as of now

use ecobite_db.staging;

-- Create a new task
create or replace task data_cleaning
    warehouse = ecobite_wh
    schedule = "USING CRON * * * * * UTC"
as
    select count(1) as numbers
    from ecobite_db.staging.stg_c360;


-- Resume the task
alter task data_cleaning resume;