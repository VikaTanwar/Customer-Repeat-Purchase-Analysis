import pandas as pd
import numpy as np
import random

# -------------------------
# Load existing CSV files
# -------------------------
customers = pd.read_csv("customers.csv")
orders = pd.read_csv("orders.csv")

# -------------------------
# Enrich customers table
# -------------------------
np.random.seed(42)
random.seed(42)

cities = ["Delhi", "Gurugram", "Noida", "Faridabad", "Ghaziabad"]
signup_sources = ["Google Ads", "Instagram", "Referral", "Organic", "Facebook Ads"]

customers["city"] = np.random.choice(cities, size=len(customers))
customers["age"] = np.random.randint(18, 60, size=len(customers))
customers["signup_source"] = np.random.choice(signup_sources, size=len(customers))

# -------------------------
# Enrich orders table
# -------------------------
payment_methods = ["UPI", "Credit Card", "Debit Card", "COD"]
order_channels = ["App", "Web"]

orders["payment_method"] = np.random.choice(payment_methods, size=len(orders))
orders["order_channel"] = np.random.choice(order_channels, size=len(orders))

# Discount flag: low value orders more likely discounted
orders["is_discounted"] = orders["order_value"].apply(
    lambda x: 1 if x <= 500 else 0
)

# -------------------------
# Save updated data
# -------------------------
customers.to_csv("customers.csv", index=False)
orders.to_csv("orders.csv", index=False)

print("✅ Data enrichment completed successfully")
