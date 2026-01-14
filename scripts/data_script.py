import pandas as pd
import numpy as np

num_customers = 1000

customers = pd.DataFrame({
    'customer_id': range(1, num_customers + 1),
    'signup_date': pd.date_range(start='2025-01-01', periods=num_customers, freq='D')
})

customers.to_csv('customers.csv', index=False)
print("customers.csv created with", len(customers), "customers.")

orders_list = []

for cust_id in range(1, num_customers + 1):

    num_orders = np.random.choice([1, 2, 3], p=[0.5, 0.3, 0.2])

    signup = pd.to_datetime(customers.loc[customers['customer_id']==cust_id, 'signup_date'].values[0])
    
    for i in range(num_orders):
        order_date = signup + pd.to_timedelta(np.random.randint(0, 90), unit='D')
        order_value = np.random.randint(100, 5000)
        orders_list.append([len(orders_list)+1, cust_id, order_date.date(), order_value])

orders = pd.DataFrame(orders_list, columns=['order_id','customer_id','order_date','order_value'])


orders.to_csv('orders.csv', index=False)
print("orders.csv created with", len(orders), "orders.")


print("\nSample Customers:")
print(customers.head())
print("\nSample Orders:")
print(orders.head())
