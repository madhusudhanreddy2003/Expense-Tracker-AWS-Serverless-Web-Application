# 💰 Expense Tracker – Serverless Web Application (AWS)

A **fully serverless expense tracking web application** built using modern **AWS cloud services**.  
This project allows users to **add, view, update, delete, filter, and analyze expenses** with visual insights — all hosted on a **scalable, cost-effective, pay-as-you-go architecture**.

---

## 🚀 Live Application

- **CloudFront URL (HTTPS):**  
  👉 https://d1cv100naf103q.cloudfront.net

---

## 📌 Features

### ✅ Frontend
- Landing page with professional UI
- Add new expenses
- View expenses dashboard
- Filter expenses by date, category, and amount
- Edit & delete expenses
- Export filtered data as CSV
- Download charts (Line & Pie)
- Responsive UI (Desktop & Mobile)

### ✅ Analytics
- Expense trend (Line Chart)
- Category-wise distribution (Pie Chart)
- “No matching expenses found” handling

### ✅ Backend
- RESTful APIs (CRUD operations)
- Serverless Lambda functions
- Persistent storage using Amazon S3 (JSON-based)
- Centralized logging with CloudWatch

---

## 🏗️ Architecture Overview

![AWS Project Architecture](aws%20architecture.png)

---


### 🔹 Architecture Highlights
- **Fully serverless** (no servers to manage)
- **Highly scalable** & **cost-efficient**
- **Secure HTTPS delivery**
- **Global CDN performance**

---

## 🧰 Tech Stack

### Frontend
- HTML5
- CSS3 (High-end UI styling)
- JavaScript (Chart.js)

### Backend (Serverless)
- AWS Lambda (Python)
- Amazon API Gateway (REST)

### Storage
- Amazon S3 (Static Website + JSON data storage)

### Networking & Security
- Amazon CloudFront (CDN + HTTPS)

### Monitoring
- Amazon CloudWatch (Logs & Metrics)

---

## 🗂️ Project Structure

```bash
├── data/
│ └── expenses.json # Expense data (stored in S3)
├── Screenshots/
├── landingpage.html # Landing page
├── index.html # Add Expense page
├── expenses.html # Dashboard & analytics
├── lambda_function.py # AWS Lambda backend logic
├── aws architecture.png # AWS Project Architecture
└── README.md # Project documentation
```

---


## 🔁 API Endpoints

```bash
| Method | Endpoint | Description |
|------|---------|-------------|
| GET | /expense | Fetch all expenses |
| POST | /expense | Add a new expense |
| PUT | /expense | Update an expense |
| DELETE | /expense | Delete an expense |
```

---

## 📊 Monitoring & Logging

- All Lambda executions are logged in **Amazon CloudWatch**
- Request IDs, execution time, and errors are tracked
- Helps in debugging, performance analysis, and reliability

---

## 🔐 Security & Best Practices

- HTTPS enabled via CloudFront
- CORS configured for API access
- Serverless IAM-based permissions
- No hardcoded credentials

---

## 💡 Why Serverless?

- No infrastructure management
- Auto-scaling
- High availability
- Pay only for what you use
- Ideal for modern cloud-native applications

---

## 📸 Screenshots (Checkout in the Repository)

- Landing Page
- Dashboard with charts
- CloudFront distribution
- Lambda + CloudWatch logs
- Architecture diagram
![Landing Page](Screenshots/Landing%20Page.png)

---

![Add Expenses Page](Screenshots/Add%20Expenses%20Page.png)

---

![Dash Borad Page](Screenshots/Dash%20Board%20page%20-%20Expenses%20Table.png)

---

![Line graph](Screenshots/Dash%20Board%20page%20-%20Expenses%20Graph.png)

---

![Pie Chart](Screenshots/Dash%20Board%20page%20-%20Categorised%20Expenses%20Pie%20Chart.png)

----

## 👨‍💻 Developed By

**Madhu Sudhan Reddy Kethari**  
🔗 GitHub: https://github.com/madhusudhanreddy2003  
🔗 LinkedIn: https://www.linkedin.com/in/madhu-sudhan-reddy-6a5124327/

---

## ⭐ Final Note

This project demonstrates **real-world cloud engineering skills**, including:
- Serverless architecture
- AWS service integration
- Frontend + backend integration
- Cloud monitoring and debugging

Feel free to ⭐ star the repository if you find it useful!


