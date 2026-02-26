WITH category_revenue AS (
    SELECT
        p.product_category_name,
        ROUND(SUM(oi.price)::numeric, 2)        AS total_revenue,
        COUNT(DISTINCT oi.order_id)              AS total_orders
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    WHERE p.product_category_name IS NOT NULL
    GROUP BY p.product_category_name
)
SELECT
    product_category_name,
    total_revenue,
    total_orders,
    ROUND(100.0 * total_revenue / SUM(total_revenue) OVER (), 2) AS revenue_share_pct
FROM category_revenue
ORDER BY total_revenue DESC
LIMIT 15;
