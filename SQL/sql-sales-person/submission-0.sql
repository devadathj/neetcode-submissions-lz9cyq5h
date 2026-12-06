-- Write your query below

SELECT sales_person.name 
FROM sales_person 
WHERE sales_person.sales_id NOT IN (
    SELECT orders.sales_id 
    FROM orders
    LEFT JOIN company
    ON orders.com_id = company.com_id
    GROUP BY orders.sales_id
    HAVING (
        SUM(
            CASE WHEN company.name = 'CRIMSON'
            THEN 1
            ELSE 0
            END
        ) > 0
    )
)