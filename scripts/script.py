import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

num_customers = 1000

customers = pd.DataFrame({
    "customer_id": range(1, num_customers + 1),
    "signup_date": pd.date_range(start="2025-01-01", periods=num_customers, freq="D")
})

orders_list = []

for cust_id in range(1, num_customers + 1):
    num_orders = np.random.choice([1, 2, 3], p=[0.5, 0.3, 0.2])
    signup = pd.to_datetime(
        customers.loc[customers["customer_id"] == cust_id, "signup_date"].values[0]
    )

    for _ in range(num_orders):
        order_date = signup + pd.to_timedelta(np.random.randint(0, 90), unit="D")
        order_value = np.random.randint(100, 5000)
        orders_list.append([
            len(orders_list) + 1,
            cust_id,
            order_date.date(),
            order_value
        ])

orders = pd.DataFrame(
    orders_list,
    columns=["order_id", "customer_id", "order_date", "order_value"]
)

cities = ["Delhi", "Gurugram", "Noida", "Faridabad", "Ghaziabad"]
signup_sources = ["Google Ads", "Instagram", "Referral", "Organic", "Facebook Ads"]

customers["city"] = np.random.choice(cities, size=len(customers))
customers["age"] = np.random.randint(18, 60, size=len(customers))
customers["signup_source"] = np.random.choice(signup_sources, size=len(customers))

payment_methods = ["UPI", "Credit Card", "Debit Card", "COD"]
order_channels = ["App", "Web"]

orders["payment_method"] = np.random.choice(payment_methods, size=len(orders))
orders["order_channel"] = np.random.choice(order_channels, size=len(orders))
orders["is_discounted"] = orders["order_value"].apply(
    lambda x: 1 if x <= 500 else 0
)

customers.to_csv("customers.csv", index=False)
orders.to_csv("orders.csv", index=False)

print("customers.csv created with", len(customers), "customers.")
print("orders.csv created with", len(orders), "orders.")
print("Data enrichment completed successfully")

print(customers.head())
print(orders.head())
