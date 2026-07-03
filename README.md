# 🏨 Hotel Booking API Automation Framework

## 📌 Project Overview

This project is a REST API Automation Framework developed using Python, Pytest, and Requests library. It automates authentication and complete CRUD operations of the Restful Booker API with positive and negative test scenarios.

---

## 🚀 Features

- API Automation using Python
- Pytest Framework
- REST API Testing
- CRUD Operations
- Authentication
- Positive Test Cases
- Negative Test Cases
- JSON Test Data
- Logging
- HTML Test Report
- Reusable BaseAPI

---

## 🛠 Tech Stack

- Python
- Pytest
- Requests
- JSON
- REST API
- HTML Report
- Git
- GitHub

---

## 📂 Project Structure

```
Hotel_Booking_API_Automation/

│── api/
│     ├── auth_api.py
│     ├── booking_api.py
│     └── base_api.py
│
│── tests/
│     ├── test_login.py
│     ├── test_create_booking.py
│     ├── test_get_booking.py
│     ├── test_update_booking.py
│     ├── test_delete_booking.py
│     └── test_negative_booking.py
│
│── utils/
│     ├── config.py
│     ├── logger.py
│     └── json_reader.py
│
│── testdata/
│     └── booking_data.json
│
│── reports/
│     └── report.html
│
│── logs/
│── requirements.txt
│── pytest.ini
│── README.md
```

---

## ✅ Test Scenarios

### Positive Tests

- Login
- Create Booking
- Get Booking
- Update Booking
- Delete Booking

### Negative Tests

- Invalid Booking ID
- Update Without Token
- Delete Without Token
- Invalid Login
- Invalid Payload

---

## ▶️ Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ Run All Tests

```bash
pytest tests -v
```

---

## ▶️ Generate HTML Report

```bash
pytest tests --html=reports/report.html --self-contained-html
```

---

## 📊 Test Result

- Total Tests : **10**
- Passed : **10**
- Failed : **0**

---

## 👩‍💻 Author

**Haseena Banu**

Python | API Automation | Manual Testing | Selenium | SQL