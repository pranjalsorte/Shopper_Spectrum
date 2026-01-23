# 🛒 Shopper Spectrum

## Customer Segmentation and Product Recommendation in E-Commerce

---

## 📌 Project Overview

**Shopper Spectrum** is an end-to-end data science project that focuses on **customer segmentation** and **product recommendation** using real-world e-commerce transaction data.
The project applies **RFM (Recency, Frequency, Monetary) analysis** and **K-Means clustering** to segment customers and provides **segment-based product recommendations** through an interactive **Streamlit web application**.

---

## 🎯 Objectives

* Perform data cleaning and preprocessing on e-commerce data
* Segment customers using **RFM analysis**
* Apply **K-Means clustering** for customer segmentation
* Label customers into business-friendly segments
* Build a **product recommendation system**
* Develop an interactive **Streamlit application**

---

## 🗂️ Project Structure

```
Shopper_Spectrum/
│
├── data/
│   └── online_retail.csv
│
├── notebooks/
│   └── shopper_spectrum_analysis.ipynb
│
├── app.py
├── requirements.txt
└── README.md
```

---

## 🛠️ Technologies Used

* **Python**
* **Pandas & NumPy** – Data manipulation
* **Scikit-learn** – Scaling & clustering
* **Streamlit** – Web application
* **Matplotlib / Seaborn** – (Optional) Visualization

---

## 📊 Methodology

### 🔹 1. Data Cleaning

* Removed missing `CustomerID` values
* Removed cancelled transactions
* Filtered invalid quantity and price values
* Converted dates and calculated total transaction amount

### 🔹 2. RFM Analysis

* **Recency:** Days since last purchase
* **Frequency:** Number of unique transactions
* **Monetary:** Total amount spent by customer

### 🔹 3. Customer Segmentation

* Scaled RFM features using `StandardScaler`
* Applied **K-Means clustering (k = 4)**
* Labeled clusters into:

  * High Value
  * Regular
  * At Risk
  * Low Value

### 🔹 4. Product Recommendation System

* Segment-based recommendations
* Top products identified based on purchase quantity per segment
* Simple and explainable logic (viva-friendly)

### 🔹 5. Streamlit Application

* User inputs **Customer ID**
* Displays:

  * Customer Segment
  * RFM values
  * Recommended products

---

## ▶️ How to Run the Project

### Step 1: Install Dependencies

```bash
python -m pip install streamlit scikit-learn pandas
```

### Step 2: Run Streamlit App

```bash
python -m streamlit run app.py
```

---

## 📸 Output

* Customer segmentation dashboard
* Personalized product recommendations
* Interactive Streamlit UI

---

## 🎓 Conclusion

This project demonstrates how **customer behavior analysis** can be used to drive **personalized marketing strategies** in e-commerce.
The modular and explainable approach makes the system easy to extend with advanced recommendation algorithms in the future.

---

## 🔮 Future Enhancements

* Collaborative filtering–based recommendations
* Real-time recommendation updates
* Advanced visualization dashboards
* Deployment on Streamlit Cloud

---

## 👤 Author

**Pranjal**

---

## 📄 License

This project is created for **educational and academic purposes**.

Working App link : https://shopperspectrums.streamlit.app/