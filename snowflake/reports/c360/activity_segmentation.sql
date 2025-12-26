use ecobite_db.intermediate;
create
or replace table ecobite_db.mart.fact_activity as (
    -- create quartile scores per feature (1=lowest, 4=highest)
    with scored as (
        select
            customer_id,
            email_open_rate,
            email_click_rate,
            web_sessions_30d,
            app_sessions_30d,
            ntile(4) over (
                order by
                    email_open_rate asc
            ) as open_q,
            ntile(4) over (
                order by
                    email_click_rate asc
            ) as click_q,
            ntile(4) over (
                order by
                    web_sessions_30d asc
            ) as web_q,
            ntile(4) over (
                order by
                    app_sessions_30d asc
            ) as app_q
        from
            ecobite_db.intermediate.inter_c360
    ),
    -- weighted composite engagement score (tune weights as needed)
    engagement as (
        select
            customer_id,
            email_open_rate,
            email_click_rate,
            web_sessions_30d,
            app_sessions_30d,
            open_q,
            click_q,
            web_q,
            app_q,
            /* example weights: clicks slightly higher than opens;
                   app sessions slightly higher than web (mobile users). */
            (0.30 * open_q) + (0.35 * click_q) + (0.15 * web_q) + (0.20 * app_q) as engagement_score
        from
            scored
    ),
    -- segment into high / medium / low using quantiles of the composite score
    final as (
        select
            customer_id,
            email_open_rate,
            email_click_rate,
            web_sessions_30d,
            app_sessions_30d,
            engagement_score,
            /* ntile on engagement score itself to get terciles: 1=low, 2=medium, 3=high */
            ntile(3) over (
                order by
                    engagement_score asc
            ) as engagement_tercile
        from
            engagement
    )
    select
        customer_id,
        email_open_rate,
        email_click_rate,
        web_sessions_30d,
        app_sessions_30d,
        web_sessions_30d + app_sessions_30d as total_session,
        engagement_score,
        case
            engagement_tercile
            when 3 then 'high'
            when 2 then 'medium'
            else 'low'
        end as engagement_segment
    from
        final
    order by
        engagement_score
);
