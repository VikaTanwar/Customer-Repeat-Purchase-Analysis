# Customer Repeat Purchase Analysis

# Overview
This project analyzes customer purchase behavior to understand **why some customers return while others churn after their first order**.  
The analysis focuses on **repeat purchase patterns**, **customer retention**, and **business drivers** such as city, channel, and discounts.

The goal is to simulate a **real-world e-commerce analytics problem** and derive insights that can help improve retention and revenue quality.

---

## Problem Statement
Many e-commerce businesses face high first-time purchases but low repeat rates.

This project answers:
- How many customers actually return?
- Which segments show stronger loyalty?
- Do discounts improve retention or attract low-quality users?
- Which channels drive long-term customers?

---

## Dataset Description
The project uses **relational data** similar to a production environment.

### Customers Table
- `customer_id` – Unique customer identifier  
- `signup_date` – Customer signup date  
- `city` – Customer location  
- `age` – Customer age  
- `signup_source` – Acquisition source  

### Orders Table
- `order_id` – Unique order identifier  
- `customer_id` – Linked customer ID  
- `order_date` – Order date  
- `order_value` – Order amount  
- `payment_method` – Mode of payment  
- `order_channel` – App or Web  
- `is_discounted` – Discount flag (1 = Yes, 0 = No)  

---

## Key Metrics Defined
- **Repeat Purchase Rate**: Percentage of customers with more than one order  
- **One-time Customers**: Customers with only one purchase  
- **Repeat Customers**: Customers with two or more purchases  

---

## Key Insights
- A significant portion of customers churn after their first purchase.
- **Non-discounted customers showed higher repeat rates** compared to discounted users.
- **Web users demonstrated stronger retention** than App users.
- Discount-based acquisition brought volume but **lower-quality repeat behavior**.

These findings highlight the trade-off between **short-term growth and long-term retention**.

---

## SQL Analysis
All SQL queries are stored in the `sql/` folder:
- `repeat_purchase_rate.sql`
- `city_wise_repeat_analysis.sql`
- `channel_discount_impact.sql`

Queries include joins, subqueries, aggregations, and business logic.

---

## Tools & Technologies
- **SQL (MySQL)** – Data analysis and insights  
- **Python (Pandas)** – Data generation and enrichment  
- **Git & GitHub** – Version control and project sharing  

---

## Business Impact
This analysis helps businesses:
- Identify high-retention customer segments  
- Reduce dependency on discounts  
- Improve acquisition channel strategy  
- Focus on long-term customer value instead of short-term volume  

---

## Author
**Vikas Singh**
