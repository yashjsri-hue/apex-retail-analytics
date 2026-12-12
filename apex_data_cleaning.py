# ==========================================
# STEP 1 - IMPORT LIBRARIES AND LOAD DATASETS
# ==========================================

import pandas as pd
import numpy as np

# Load datasets
orders = pd.read_csv("orders.csv")
customers = pd.read_csv("customers.csv")
products = pd.read_csv("products.csv")
marketing = pd.read_csv("marketing.csv")

print("All four datasets loaded successfully!")

# ==========================================
# STEP 2 - CHECK DATASET DIMENSIONS
# ==========================================

print("Orders:", orders.shape)
print("Customers:", customers.shape)
print("Products:", products.shape)
print("Marketing:", marketing.shape)

# ==========================================
# STEP 3 - IDENTIFY MISSING VALUES
# ==========================================

for name, df in {
    "Orders": orders,
    "Customers": customers,
    "Products": products,
    "Marketing": marketing
}.items():

    print("\nDataset:", name)
    print(df.isnull().sum())

# ==========================================
# STEP 4 - IDENTIFY DUPLICATE RECORDS
# ==========================================

datasets = {
    "Orders": orders,
    "Customers": customers,
    "Products": products,
    "Marketing": marketing
}

for name, df in datasets.items():

    print("\nDataset:", name)

    print("Exact duplicates:", df.duplicated().sum())

# Check duplicate Order_Line_ID

print(
    "Duplicate Order_Line_ID:",
    orders["Order_Line_ID"].duplicated().sum()
)

# Check duplicate Customer_ID

print(
    "Duplicate Customer_ID:",
    customers["Customer_ID"].duplicated().sum()
)

# Check duplicate Product_ID

print(
    "Duplicate Product_ID:",
    products["Product_ID"].duplicated().sum()
)

# ==========================================
# STEP 5 - IDENTIFY INVALID VALUES
# ==========================================

# ORDERS DATASET

print("\n--- ORDERS ---")

print("Invalid Quantity:",
      (orders["Quantity"] <= 0).sum())

print("Invalid Unit Price:",
      (orders["Unit_Price_INR"] <= 0).sum())

print("Invalid Discount:",
      ((orders["Discount_Percent"] < 0) |
       (orders["Discount_Percent"] > 100)).sum())

print("Invalid Delivery Days:",
      (orders["Delivery_Days"] < 0).sum())


# PRODUCTS DATASET

print("\n--- PRODUCTS ---")

print("Invalid Unit Cost:",
      (products["Unit_Cost_INR"] <= 0).sum())

print("Invalid List Price:",
      (products["List_Price_INR"] <= 0).sum())


# MARKETING DATASET

print("\n--- MARKETING ---")

print("Invalid Campaign Spend:",
      (marketing["Campaign_Spend_INR"] < 0).sum())

print("Clicks Greater Than Impressions:",
      (marketing["Clicks"] > marketing["Impressions"]).sum())

# ==========================================
# STEP 6 - IDENTIFY INCONSISTENT VALUES
# ==========================================

# PRODUCTS DATASET

print("\n--- PRODUCT CATEGORIES ---")
print(products["Category"].value_counts(dropna=False))

# ORDERS DATASET

print("\n--- SALES CHANNELS ---")
print(orders["Sales_Channel"].value_counts(dropna=False))

# CUSTOMERS DATASET

print("\n--- CUSTOMER SEGMENTS ---")
print(customers["Customer_Segment"].value_counts(dropna=False))

print("\n--- ACQUISITION CHANNELS ---")
print(customers["Acquisition_Channel"].value_counts(dropna=False))

# ==========================================
# STEP 6A - STANDARDIZE INCONSISTENT VALUES
# ==========================================

# Correct product category

products["Category"] = products["Category"].replace({
    "electronic": "Electronics"
})

# Correct sales channel

orders["Sales_Channel"] = orders["Sales_Channel"].replace({
    "mobile app": "Mobile App"
})

# Verify corrections

print("Product Categories:")
print(products["Category"].value_counts(dropna=False))

print("\nSales Channels:")
print(orders["Sales_Channel"].value_counts(dropna=False))

# ==========================================
# STEP 7 - CHECK AND CORRECT DATA TYPES
# ==========================================

# CHECK DATA TYPES BEFORE CONVERSION
print("--- BEFORE CONVERSION ---")

print("\nOrders:")
print(orders.dtypes)

print("\nCustomers:")
print(customers.dtypes)

print("\nMarketing:")
print(marketing.dtypes)


# CONVERT DATE COLUMNS
orders["Order_Date"] = pd.to_datetime(
    orders["Order_Date"], errors="coerce"
)

customers["Signup_Date"] = pd.to_datetime(
    customers["Signup_Date"], errors="coerce"
)

marketing["Month"] = pd.to_datetime(
    marketing["Month"], format="%Y-%m", errors="coerce"
)


# CHECK DATA TYPES AFTER CONVERSION
print("\n--- AFTER CONVERSION ---")

print("Orders Order_Date:", orders["Order_Date"].dtype)
print("Customers Signup_Date:", customers["Signup_Date"].dtype)
print("Marketing Month:", marketing["Month"].dtype)


# CHECK WHETHER DATE CONVERSION CREATED MISSING VALUES
print("\n--- INVALID DATE CHECK ---")

print("Orders invalid dates:", orders["Order_Date"].isna().sum())
print("Customers invalid dates:", customers["Signup_Date"].isna().sum())
print("Marketing invalid dates:", marketing["Month"].isna().sum())

# ==========================================
# STEP 8 - RECHECK DATA QUALITY
# ==========================================

# UPDATE DATASET REFERENCES
datasets = {
    "Orders": orders,
    "Customers": customers,
    "Products": products,
    "Marketing": marketing
}

for name, df in datasets.items():

    print("\nDATASET:", name)

    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    print("Missing Values:", df.isnull().sum().sum())

    print("Exact Duplicates:", df.duplicated().sum())

# ==========================================
# STEP 9 - INVESTIGATE MISSING VALUES
# ==========================================

for name, df in datasets.items():

    print("\nDATASET:", name)

    missing = df.isnull().sum()

    print(missing[missing > 0])

# ==========================================
# STEP 10 - INVESTIGATE MISSING DELIVERY DAYS
# ==========================================

missing_delivery = orders[
    orders["Delivery_Days"].isnull()
]

print("--- ORDER STATUS OF MISSING DELIVERY DAYS ---")

print(missing_delivery["Order_Status"].value_counts(dropna=False))

print("\n--- RETURN FLAG ---")

print(missing_delivery["Return_Flag"].value_counts(dropna=False))

print("\n--- SAMPLE RECORDS ---")

print(
    missing_delivery[
        ["Order_ID", "Order_Date", "Order_Status",
         "Delivery_Days", "Return_Flag"]
    ].head(10)
)

# ==========================================
# STEP 11 - INVESTIGATE MISSING CUSTOMER IDs
# ==========================================

missing_customer = orders[
    orders["Customer_ID"].isnull()
]

print("--- MISSING CUSTOMER ID RECORDS ---")

print(
    missing_customer[
        ["Order_Line_ID", "Order_ID", "Order_Date",
         "Product_ID", "Order_Status"]
    ]
)

print("\n--- CHECK OTHER LINES WITH SAME ORDER IDs ---")

for order_id in missing_customer["Order_ID"].unique():

    print("\nOrder ID:", order_id)

    print(
        orders[orders["Order_ID"] == order_id][
            ["Order_Line_ID", "Order_ID", "Customer_ID",
             "Order_Date", "Order_Status"]
        ]
    )

# ==========================================
# STEP 12 - VALIDATE CUSTOMER ID MATCHES
# ==========================================

for order_id in missing_customer["Order_ID"].unique():

    valid_ids = orders.loc[
        orders["Order_ID"] == order_id,
        "Customer_ID"
    ].dropna().unique()

    print(order_id, "->", valid_ids)

# ==========================================
# STEP 13 - RECOVER MISSING CUSTOMER IDs
# ==========================================

for order_id in missing_customer["Order_ID"].unique():

    valid_id = orders.loc[
        (orders["Order_ID"] == order_id) &
        (orders["Customer_ID"].notna()),
        "Customer_ID"
    ].iloc[0]

    orders.loc[
        (orders["Order_ID"] == order_id) &
        (orders["Customer_ID"].isna()),
        "Customer_ID"
    ] = valid_id


# VERIFY CORRECTION
print("Remaining missing Customer_ID values:",
      orders["Customer_ID"].isnull().sum())

print("\nRecovered records:")

print(
    orders[orders["Order_ID"].isin(
        ["ORD00023", "ORD00155", "ORD00451"]
    )][["Order_ID", "Customer_ID"]]
)

# ==========================================
# STEP 14 - INVESTIGATE MISSING CUSTOMER DATA
# ==========================================

missing_customers = customers[
    customers[["City", "State", "Customer_Segment"]]
    .isnull()
    .any(axis=1)
]

print("--- CUSTOMER RECORDS WITH MISSING VALUES ---")

print(missing_customers.to_string(index=False))

print("\n--- CHECK MISSING VALUE COUNTS ---")

print(missing_customers[
    ["Customer_ID", "City", "State", "Customer_Segment"]
].isnull().sum())

# ==========================================
# STEP 15 - INVESTIGATE CUSTOMER ORDER HISTORY
# ==========================================

customer_ids = ["C0018", "C0090", "C0212"]

for customer_id in customer_ids:

    print("\nCUSTOMER ID:", customer_id)

    customer_orders = orders[
        orders["Customer_ID"] == customer_id
    ]

    print("Total order lines:", len(customer_orders))

    print(
        customer_orders[
            ["Order_ID", "Order_Date", "Sales_Channel",
             "Order_Status", "Quantity"]
        ].head(10)
    )

# ==========================================
# STEP 16 - ANALYSE CUSTOMER SEGMENTS
# ==========================================

print("--- CUSTOMER SEGMENT DISTRIBUTION ---")

print(
    customers["Customer_Segment"].value_counts(
        dropna=False
    )
)

print("\n--- CUSTOMER SIGNUP DATE RANGE ---")

print("Earliest signup:", customers["Signup_Date"].min())
print("Latest signup:", customers["Signup_Date"].max())

print("\n--- CUSTOMER SEGMENT EXAMPLES ---")

print(
    customers[
        ["Customer_ID", "Signup_Date", "Customer_Segment"]
    ].head(15).to_string(index=False)
)

# ==========================================
# STEP 17 - INVESTIGATE MISSING PRODUCT DATA
# ==========================================

missing_products = products[
    products[
        ["Product_ID", "Product_Name", "Category", "Unit_Cost_INR"]
    ].isnull().any(axis=1)
]

print("--- PRODUCTS WITH MISSING VALUES ---")

print(missing_products.to_string(index=False))

print("\n--- MISSING VALUE COUNTS ---")

print(missing_products.isnull().sum())

# ==========================================
# STEP 18 - INVESTIGATE PRODUCT REFERENCES
# ==========================================

print("--- PRODUCT DATASET ---")

print(products.to_string(index=False))

print("\n--- ORDER PRODUCT ID SUMMARY ---")

print(orders["Product_ID"].value_counts(dropna=False).sort_index())

print("\n--- MISSING PRODUCT ID IN ORDERS ---")

print("Missing Product_ID in Orders:",
      orders["Product_ID"].isnull().sum())

# ==========================================
# STEP 19 - VALIDATE PRODUCT REFERENCES
# ==========================================

print("--- DUPLICATE PRODUCT IDs ---")

print(
    products[
        products["Product_ID"].notna()
    ]["Product_ID"].duplicated().sum()
)

print("\n--- DUPLICATE PRODUCT NAMES ---")

print(
    products[
        products["Product_Name"].notna()
    ]["Product_Name"].duplicated().sum()
)

print("\n--- UNMATCHED ORDER PRODUCT IDs ---")

valid_product_ids = products["Product_ID"].dropna()

unmatched_ids = orders[
    ~orders["Product_ID"].isin(valid_product_ids)
]["Product_ID"].unique()

print(unmatched_ids)

# ==========================================
# STEP 20 - INVESTIGATE DUPLICATE ORDER LINES
# ==========================================

print("--- EXACT DUPLICATE RECORDS ---")

duplicates = orders[
    orders.duplicated(keep=False)
].sort_values("Order_Line_ID")

print(duplicates.to_string(index=False))

print("\n--- DUPLICATE ORDER LINE IDs ---")

duplicate_ids = orders[
    orders.duplicated("Order_Line_ID", keep=False)
].sort_values("Order_Line_ID")

print(duplicate_ids.to_string(index=False))

# ==========================================
# STEP 21 - REMOVE EXACT DUPLICATES
# ==========================================

print("Rows before removal:", len(orders))

orders = orders.drop_duplicates(keep="first").copy()

print("Rows after removal:", len(orders))

print("Remaining exact duplicates:",
      orders.duplicated().sum())

print("Remaining duplicate Order_Line_ID:",
      orders["Order_Line_ID"].duplicated().sum())

# ==========================================
# STEP 22 - INVESTIGATE INVALID ORDER VALUES
# ==========================================

print("--- INVALID QUANTITY ---")

print(orders[orders["Quantity"] <= 0].to_string(index=False))

print("\n--- INVALID UNIT PRICE ---")

print(orders[orders["Unit_Price_INR"] <= 0].to_string(index=False))

print("\n--- INVALID DISCOUNT ---")

print(
    orders[
        (orders["Discount_Percent"] < 0) |
        (orders["Discount_Percent"] > 100)
    ].to_string(index=False)
)

print("\n--- INVALID DELIVERY DAYS ---")

print(orders[orders["Delivery_Days"] < 0].to_string(index=False))

# ==========================================
# STEP 23 - COMPARE ORDER PRICES WITH PRODUCT MASTER
# ==========================================

problem_orders = orders[
    (orders["Unit_Price_INR"] <= 0) |
    (orders["Discount_Percent"] < 0) |
    (orders["Discount_Percent"] > 100)
]

price_check = problem_orders.merge(
    products[
        ["Product_ID", "Product_Name",
         "Unit_Cost_INR", "List_Price_INR"]
    ],
    on="Product_ID",
    how="left"
)

print("--- PRICE AND DISCOUNT VALIDATION ---")

print(
    price_check[
        ["Order_Line_ID", "Product_ID", "Unit_Price_INR",
         "Discount_Percent", "Unit_Cost_INR", "List_Price_INR"]
    ].to_string(index=False)
)

# ==========================================
# STEP 24 - INVESTIGATE INVALID PRODUCT VALUES
# ==========================================

print("--- INVALID UNIT COST ---")

print(
    products[products["Unit_Cost_INR"] <= 0]
    .to_string(index=False)
)

print("\n--- INVALID LIST PRICE ---")

print(
    products[products["List_Price_INR"] <= 0]
    .to_string(index=False)
)

# ==========================================
# STEP 25 - INVESTIGATE INVALID MARKETING VALUES
# ==========================================

print("--- NEGATIVE CAMPAIGN SPEND ---")

print(
    marketing[marketing["Campaign_Spend_INR"] < 0]
    .to_string(index=False)
)

print("\n--- CLICKS GREATER THAN IMPRESSIONS ---")

print(
    marketing[marketing["Clicks"] > marketing["Impressions"]]
    .to_string(index=False)
)

# ==========================================
# STEP 26 - CREATE INVALID DATA ISSUE SUMMARY
# ==========================================

issues = {
    "Invalid Quantity": (orders["Quantity"] <= 0).sum(),

    "Invalid Unit Price": (orders["Unit_Price_INR"] <= 0).sum(),

    "Invalid Discount": (
        (orders["Discount_Percent"] < 0) |
        (orders["Discount_Percent"] > 100)
    ).sum(),

    "Invalid Delivery Days": (orders["Delivery_Days"] < 0).sum(),

    "Invalid Product Unit Cost": (products["Unit_Cost_INR"] <= 0).sum(),

    "Invalid Product List Price": (products["List_Price_INR"] <= 0).sum(),

    "Negative Campaign Spend": (
        marketing["Campaign_Spend_INR"] < 0
    ).sum(),

    "Clicks Greater Than Impressions": (
        marketing["Clicks"] > marketing["Impressions"]
    ).sum()
}

issue_summary = pd.DataFrame(
    list(issues.items()),
    columns=["Issue", "Affected Records"]
)

print(issue_summary.to_string(index=False))

# ==========================================
# STEP 27 - CREATE DATA QUALITY FLAGS
# ==========================================

# ORDERS
orders["Invalid_Quantity"] = orders["Quantity"] <= 0

orders["Invalid_Unit_Price"] = orders["Unit_Price_INR"] <= 0

orders["Invalid_Discount"] = (
    (orders["Discount_Percent"] < 0) |
    (orders["Discount_Percent"] > 100)
)

orders["Invalid_Delivery_Days"] = orders["Delivery_Days"] < 0


# PRODUCTS
products["Invalid_Unit_Cost"] = products["Unit_Cost_INR"] <= 0

products["Invalid_List_Price"] = products["List_Price_INR"] <= 0


# MARKETING
marketing["Invalid_Campaign_Spend"] = (
    marketing["Campaign_Spend_INR"] < 0
)

marketing["Invalid_Clicks"] = (
    marketing["Clicks"] > marketing["Impressions"]
)


print("Data quality flags created successfully.")

print("\nOrders flagged:")
print(orders[[
    "Invalid_Quantity",
    "Invalid_Unit_Price",
    "Invalid_Discount",
    "Invalid_Delivery_Days"
]].sum())

print("\nProducts flagged:")
print(products[[
    "Invalid_Unit_Cost",
    "Invalid_List_Price"
]].sum())

print("\nMarketing flagged:")
print(marketing[[
    "Invalid_Campaign_Spend",
    "Invalid_Clicks"
]].sum())

# ==========================================
# STEP 29 - FINAL DATA QUALITY VALIDATION
# ==========================================

datasets = {
    "Orders": orders,
    "Customers": customers,
    "Products": products,
    "Marketing": marketing
}

for name, df in datasets.items():

    print(f"\n--- {name} ---")

    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing Values:", df.isnull().sum().sum())
    print("Exact Duplicates:", df.duplicated().sum())

# ==========================================
# STEP 30 - EXPORT CLEANED DATASETS
# ==========================================

orders.to_csv(
    "orders_cleaned.csv",
    index=False
)

customers.to_csv(
    "customers_cleaned.csv",
    index=False
)

products.to_csv(
    "products_cleaned.csv",
    index=False
)

marketing.to_csv(
    "marketing_cleaned.csv",
    index=False
)

print("All cleaned datasets exported successfully!")
