import pandas as pd

sales = pd.read_csv("raw_data/sales_transactions_raw.csv", parse_dates=["transaction_date"])
customers = pd.read_csv("raw_data/customers.csv")
products = pd.read_csv("raw_data/products.csv")
employees = pd.read_csv("raw_data/employees.csv")
payments = pd.read_csv("raw_data/payments.csv")

print(sales.head())
print(sales.info())
print(sales.describe())
print(sales.isnull().sum())
print(sales.sample(5))

print(sales[["quantity","unit_price","total_amount"]].describe())

# Quantity shows unusually high value (80) — in real dataset, need to:
# 1. Join with customers table to get customer_type
# 2. Check if transaction is Wholesale or Retail
# 3. Investigate potential data entry / typo errors if Retail
# 4. Flag for validation, do not delete blindly

# customers_small = customers[["customer_id", "customer_type"]]

# sales_enriched = sales.merge(
#     customers_small,
#     on="customer_id",
#     how="left"
# )
# print(sales_enriched.groupby("customer_type")["quantity"].describe())

# Count duplicate transaction_id
duplicate_count = sales["transaction_id"].duplicated().sum()
print(f"Duplicate transaction_id count: {duplicate_count}")

# Check for invalid quantity or unit_price
invalid_qty = sales[sales["quantity"] <= 0].shape[0]
invalid_price = sales[sales["unit_price"] <= 0].shape[0]

print(f"Invalid quantity rows: {invalid_qty}")
print(f"Invalid unit_price rows: {invalid_price}")


#  If we found any negative or 0 then we Remove invalid quantities & amounts like this
# sales=sales[(sales["quantity"]>0) & (sales["unit_price"]>0)]
sales["total_amount"]=sales["quantity"]*sales["unit_price"]

# Count failed payments
failed_count = payments[payments["payment_status"] != "Success"].shape[0]
print(f"Failed payments: {failed_count}")

# Keep only sales with successful payment
valid_payments = payments[payments["payment_status"] == "Success"]["payment_id"]
sales = sales[sales["payment_id"].isin(valid_payments)]
# Keep only transactions with successful payment status

# Check unique values in gender column
print(customers["gender"].value_counts())

# Standardize customer gender
customers["gender"]=customers["gender"].replace({
    "M":"Male",
    "F":"Female"
})
# Standardize gender values to 'Male' and 'Female' for consistency

# Count inactive employees
inactive_employees = employees[employees["status"] != "Active"]["employee_id"].nunique()
print(f"Inactive employees: {inactive_employees}")

# Remove sales by inactive employees
active_employees = employees[employees["status"] == "Active"]["employee_id"]
sales = sales[sales["employee_id"].isin(active_employees)]
# Remove sales by inactive employees to ensure only valid employee sales

# Count discontinued products
discontinued_products = products[products["status"] != "Active"]["product_id"].nunique()
print(f"Discontinued products: {discontinued_products}")


# Remove discontinued products sales
active_products = products[products["status"]=='Active']["product_id"]
sales= sales[sales["product_id"].isin(active_products)]
# Remove sales of discontinued products for accurate reporting

# final clean dataset save
sales.to_csv("cleaned_data/cleaned_sales_data.csv",index=False)
customers.to_csv("cleaned_data/cleaned_customers.csv",index=False)
products.to_csv("cleaned_data/cleaned_products.csv",index=False)
employees.to_csv("cleaned_data/cleaned_employees.csv",index=False)

