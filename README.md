# 📊 Centralized Supply Chain Management Dashboard

A complete data-driven Supply Chain Management (SCM) dashboard built using **Streamlit, SQLite, and Machine Learning (ARIMA)**.

---

## 🚀 Features

* 📦 Inventory Management Dashboard
* 📈 Order Trend Analysis
* 🤖 Demand Forecasting (ARIMA Model)
* 🏢 Warehouse Utilization Monitoring
* ⚠ Alerts for:

  * Low Stock
  * Overloaded Warehouses
  * Underutilized Warehouses
  * Delayed Orders

---

## 🧠 Tech Stack

* **Frontend**: Streamlit
* **Backend**: Python
* **Database**: SQLite
* **ML Model**: ARIMA (Time Series Forecasting)
* **Libraries**:

  * pandas
  * numpy
  * statsmodels

---

## 📂 Project Structure

```
SCM_DASHBOARD/
│
├── app.py
├── run_sql.py
├── test_db.py
│
├── database/
│   ├── scm.sql
│
├── modules/
│   ├── overview.py
│   ├── inventory.py
│   ├── orders.py
│   ├── warehouse.py
│
├── utils/
│   ├── db_connection.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/JANVIMSHETTY/SCM-miniproject.git
cd SCM-miniproject
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Create Database

```bash
python run_sql.py
```

---

### 4️⃣ Run the application

```bash
streamlit run app.py
```

---

## 🌐 Open in Browser

```
http://localhost:8501
```

---

## 📊 Key Highlights

* Realistic supply chain dataset
* Multi-warehouse inventory tracking
* Demand forecasting using time-series models
* Interactive dashboards with insights

---

## 🎯 Future Improvements

* Add real-time data integration
* Improve forecasting accuracy
* Add supplier analytics
* Deploy on cloud (Streamlit Cloud / AWS)

---

## 👩‍💻 Author

- Janvi M Shetty  
- Jyothi M   
- Epari Diya Jasmine
