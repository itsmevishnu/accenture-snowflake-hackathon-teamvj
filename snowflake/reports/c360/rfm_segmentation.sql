-- assumes columns: customer_id, recency_days, frequency_12m, monetary_12m_usd
create
or replace table ecobite_db.mart.fact_rfm_segment as (
    with rfm_base as (
        select
            customer_id,
            recency_days,
            frequency_12m,
            monetary_12m_usd
        from
            ecobite_db.intermediate.inter_c360
    ),
    -- create quartile scores (1=lowest, 4=highest)
    rfm_scored as (
        select
            customer_id,
            recency_days,
            frequency_12m,
            monetary_12m_usd,
            /* recency: lower is better → sort asc, then invert so 4=best */
            5 - ntile(4) over (
                order by
                    recency_days asc
            ) as r_score,
            /* frequency: higher is better → desc */
            ntile(4) over (
                order by
                    frequency_12m desc
            ) as f_score,
            /* monetary: higher is better → desc */
            ntile(4) over (
                order by
                    monetary_12m_usd desc
            ) as m_score
        from
            rfm_base
    ),
    -- segment mapping (example logic; tweak to taste)
    rfm_segmented as (
        select
            customer_id,
            recency_days,
            frequency_12m,
            monetary_12m_usd,
            r_score,
            f_score,
            m_score,
            case
                when r_score >= 3
                and f_score >= 3
                and m_score >= 3 then 'champions'
                when r_score >= 3
                and f_score >= 3 then 'loyal'
                when r_score >= 3
                and m_score >= 3 then 'big spenders'
                when r_score = 4
                and f_score <= 2
                and m_score <= 2 then 'new customers'
                when r_score <= 2
                and f_score >= 3 then 'at-risk (formerly frequent)'
                when r_score <= 2
                and m_score >= 3 then 'at-risk (high value)'
                when f_score >= 3
                and m_score <= 2 then 'frequent-low spend'
                when f_score <= 2
                and m_score >= 3 then 'infrequent-high spend'
                else 'needs attention'
            end as rfm_segment
        from
            rfm_scored
    ) -- final labeled customers (one row per customer)
    select
        customer_id,
        recency_days,
        frequency_12m,
        monetary_12m_usd,
        r_score,
        f_score,
        m_score,
        rfm_segment
    from
        rfm_segmented
);
select
    *
from
    ecobite_db.mart.fact_rfm_segment
limit
    10;
