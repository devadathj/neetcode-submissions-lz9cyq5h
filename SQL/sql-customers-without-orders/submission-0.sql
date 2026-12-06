-- Write your query below

SELECT customers.name AS name
FROM customers
LEFT JOIN orders
ON customers.id = orders.customer_id
GROUP BY customers.id
HAVING count(orders.id) = 0