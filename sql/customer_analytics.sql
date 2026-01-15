CREATE DATABASE customer_analytics;
USE customer_analytics;

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    signup_date DATE,
    city VARCHAR(50),
    age INT,
    signup_source VARCHAR(50)
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    order_value DECIMAL(10,2),
    payment_method VARCHAR(30),
    order_channel VARCHAR(20),
    is_discounted TINYINT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- LOAD DATA INFILE 'C:/Users/vikas/OneDrive/Desktop/DA Project/Customer-Repeat-Purchase-Analysis/data/customers.csv'
-- INTO TABLE customers
-- FIELDS TERMINATED BY ','
-- LINES TERMINATED BY '\r\n'
-- IGNORE 1 ROWS
-- (customer_id, signup_date, city, age, signup_source);

-- LOAD DATA INFILE 'C:/Users/vikas/OneDrive/Desktop/DA Project/Customer-Repeat-Purchase-Analysis/data/orders.csv'
-- INTO TABLE orders
-- FIELDS TERMINATED BY ','
-- LINES TERMINATED BY '\r\n'
-- IGNORE 1 ROWS
-- (order_id, customer_id, order_date, order_value, payment_method, order_channel, is_discounted);


-- Ques 1 - How many customers are new and how many are repeaters?

SELECT
    COUNT(DISTINCT customer_id) AS total_customers,
    SUM(CASE WHEN order_count = 1 THEN 1 ELSE 0 END) AS one_time_customers,
    SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) AS repeat_customers,
    ROUND(
        100.0 * SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) / COUNT(DISTINCT customer_id), 2
    ) AS repeat_purchase_rate
FROM (
	SELECT customer_id, COUNT(order_id) AS order_count
    FROM orders
    GROUP BY customer_id
) t;

-- I calculated repeat purchase rate to evaluate customer retention health.

-- Ques - 2 In which city customers repeat maximun?

SELECT c.city,
    COUNT(DISTINCT c.customer_id) AS total_customers,
    SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) AS repeat_customers,
    ROUND(
        100.0 * SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) / COUNT(DISTINCT c.customer_id), 2
    ) AS repeat_rate
FROM (
    SELECT customer_id, COUNT(order_id) AS order_count
    FROM orders
    GROUP BY customer_id
) o
JOIN customers c
    ON o.customer_id = c.customer_id
GROUP BY c.city
ORDER BY repeat_rate DESC;

-- I analyzed city-level repeat behavior to identify high-retention and low-retention markets.

-- Ques - 3 Do App vs Web vs DIscount impact repeat purchases?
 
 SELECT o.order_channel, o.is_discounted,
    COUNT(DISTINCT o.customer_id) AS total_customers,
    SUM(CASE WHEN oc.order_count > 1 THEN 1 ELSE 0 END) AS repeat_customers,
    ROUND(
        100.0 * SUM(CASE WHEN oc.order_count > 1 THEN 1 ELSE 0 END) / COUNT(DISTINCT o.customer_id), 2
    ) AS repeat_rate
FROM orders o
JOIN (
    SELECT customer_id, COUNT(order_id) AS order_count
    FROM orders
    GROUP BY customer_id
) oc
    ON o.customer_id = oc.customer_id
GROUP BY o.order_channel, o.is_discounted
ORDER BY repeat_rate DESC;
-- I evaluated the impact of acquisition channel and discounting on repeat purchase behavior.
-- 	Non-discounted customers are more loyal than discounted ones
-- 	Web channel shows stronger retention than App
-- 	Discounts increase acquisition but reduce repeat quality

