-- create a virtual wharehouse
create warehouse ecobite_wh with warehouse_size = 'xsmall' auto_suspend = 60;
-- Use the newly created warehouse
use warehouse ecobite_wh;
-- Create a database for storing the data
create
or replace database ecobite_db;
-- Create a schema
create
or replace schema ecobite_db.data;
select
    *
from
    ecobite_db.data.c360
limit
    5;

-- Rename the schema name from data to staging and delete data schema
drop schema data;
alter schema lnd rename to staging;

-- Create intermediate and final tables
create
or replace schema intermediate;

create
or replace schema mart;

-- Inspecting customer 360 table
select
    *
from
    ecobite_db.staging.c360
limit
    5;

-- Rename table based on coding conversion
alter table
    ecobite_db.mart.stg_c360 rename to ecobite_db.staging.stg_c360;
alter table
    ecobite_db.mart.stg_orders rename to ecobite_db.staging.stg_orders;
alter table
    ecobite_db.mart.inter_c360 rename to ecobite_db.intermediate.inter_c360;
drop table ecobite_db.mart.rfm_segment_fact;

select
    *
from
    ecobite_db.intermediate.inter_c360
limit
    10;

-- List out the parameters available
show parameters in account;

-- Enabling cortex for all regions
alter account
set
    cortex_enabled_cross_region = 'any_region';

-- Create an integration with google cloud
create
or replace storage integration gcs_demo type = external_stage storage_provider = gcs enabled = true storage_allowed_locations = ('gcs://snowflake-hack-demo/');

-- Check the status of the connection
desc storage integration gcs_demo;

-- Create a file format
use ecobite_db.staging;
create
or replace file format file_csv type = csv field_delimiter = ',' skip_header = 1 null_if = ('', 'null');

-- Create an external stage
use ecobite_db.staging;
create
    or replace stage stg_gcs_data url = 'gcs://snowflake-hack-demo/' storage_integration = gcs_demo file_format = file_csv;

-- Check connection established or not
list @stg_gcs_data;
    
-- Copy data to table
use ecobite_db.staging;
copy into stg_c360
from
    @stg_gcs_data pattern = 'ecobite_c360' file_format = (format_name = file_csv) on_error = 'continue' -- or 'abort_statement'/'skip_file'
    validation_mode = 'return_errors';