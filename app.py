# ============================================
# Shopper Spectrum: Streamlit Application
# Customer Segmentation & Product Recommendation
# ============================================

# -------- Import required libraries --------
import streamlit as st
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


# ============================================
# FUNCTION: Load and clean dataset
# ============================================
# st.cache_data helps speed up the app by caching data
@st.cache_data
def load_data():
    """
    Loads the online retail dataset and performs
    necessary data cleaning steps.
    """
    # Load dataset from data folder
    df = pd.read_csv("data/online_retail.csv", encoding="latin1")

    # Remove rows where CustomerID is missing
    df = df.dropna(subset=["CustomerID"])

    # Convert CustomerID to integer
    df["CustomerID"] = df["CustomerID"].astype(int)

    # Remove cancelled transactions (InvoiceNo starting with 'C')
    df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

    # Remove invalid quantity and price values
    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]

    # Convert InvoiceDate to datetime format
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    # Create TotalAmount column
    df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

    return df


# Load cleaned dataset
df = load_data()


# ============================================
# RFM FEATURE ENGINEERING
# ============================================

# Reference date is set as one day after the last transaction
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# Create RFM table
rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (reference_date - x.max()).days,  # Recency
    "InvoiceNo": "nunique",                                   # Frequency
    "TotalAmount": "sum"                                      # Monetary
}).reset_index()

# Rename columns properly
rfm.columns = ["CustomerID", "Recency", "Frequency", "Monetary"]


# ============================================
# FEATURE SCALING
# ============================================

# StandardScaler is required for K-Means clustering
scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(
    rfm[["Recency", "Frequency", "Monetary"]]
)


# ============================================
# K-MEANS CLUSTERING
# ============================================

# Apply K-Means with 4 clusters
kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

rfm["Cluster"] = kmeans.fit_predict(rfm_scaled)


# ============================================
# CUSTOMER SEGMENT LABELING
# ============================================

def label_segment(row):
    """
    Assigns business-friendly segment labels
    based on RFM values.
    """
    if row["Recency"] <= rfm["Recency"].median() and row["Monetary"] >= rfm["Monetary"].median():
        return "High Value"
    elif row["Frequency"] >= rfm["Frequency"].median():
        return "Regular"
    elif row["Recency"] > rfm["Recency"].median():
        return "At Risk"
    else:
        return "Low Value"

# Apply segmentation logic
rfm["Segment"] = rfm.apply(label_segment, axis=1)


# ============================================
# PRODUCT RECOMMENDATION LOGIC
# ============================================

# Merge customer segments back to transaction data
df_merged = df.merge(
    rfm[["CustomerID", "Segment"]],
    on="CustomerID",
    how="left"
)

# Find top purchased products for each segment
top_products = (
    df_merged
    .groupby(["Segment", "Description"])["Quantity"]
    .sum()
    .reset_index()
    .sort_values(["Segment", "Quantity"], ascending=[True, False])
)

def recommend_products(customer_id, top_n=5):
    """
    Recommends top N products based on
    the customer's segment.
    """
    segment = rfm.loc[
        rfm["CustomerID"] == customer_id, "Segment"
    ]

    if segment.empty:
        return []

    segment = segment.values[0]

    recommendations = (
        top_products[top_products["Segment"] == segment]
        .head(top_n)["Description"]
        .tolist()
    )

    return recommendations


# ============================================
# STREAMLIT USER INTERFACE
# ============================================

st.title("🛒 Shopper Spectrum")
st.subheader("Customer Segmentation & Product Recommendation System")

# Customer ID input
customer_id = st.number_input(
    "Enter Customer ID",
    min_value=int(rfm["CustomerID"].min()),
    max_value=int(rfm["CustomerID"].max()),
    step=1
)

# Button to fetch customer insights
if st.button("Get Customer Insights"):
    customer_data = rfm[rfm["CustomerID"] == customer_id]

    if customer_data.empty:
        st.error("Customer ID not found.")
    else:
        st.success("Customer Found!")

        # Display customer RFM details
        st.write("### 📊 Customer Details")
        st.write("**Segment:**", customer_data["Segment"].values[0])
        st.write("**Recency:**", customer_data["Recency"].values[0])
        st.write("**Frequency:**", customer_data["Frequency"].values[0])
        st.write("**Monetary Value:**", round(customer_data["Monetary"].values[0], 2))

        # Display recommendations
        st.write("### 🛍️ Recommended Products")
        recommendations = recommend_products(customer_id)

        if recommendations:
            for product in recommendations:
                st.write("•", product)
        else:
            st.write("No recommendations available.")
