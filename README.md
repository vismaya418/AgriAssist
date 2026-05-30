# 🌾 Agri Assist – Web-Based Agricultural Platform

## Overview

Agri Assist is a web-based agricultural platform developed using Python and Flask to support farmers with crop management, weather updates, fertilizer recommendations, and market price information. The platform provides an easy-to-use interface that helps farmers access important agricultural resources and make informed decisions.

---

## Features

### 👨‍🌾 User Management

* Farmer Registration
* Farmer Login
* Secure Session Management
* Logout Functionality

### ☁ Weather Updates

* Real-time weather information
* Temperature details
* Humidity levels
* Weather conditions
* Wind speed updates

### 🌱 Crop Management

* Add crop details
* View crop records
* Manage farming activities
* Track cultivated crops

### 🧪 Fertilizer Guide

* Crop-specific fertilizer recommendations
* Fertilizer usage guidance
* Improved crop growth suggestions

### 📈 Market Prices

* Agricultural market price information
* Crop price display
* Market awareness for farmers

---

## Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap (Optional)

### Backend

* Python
* Flask

### Database

* SQLite

### APIs

* OpenWeatherMap API

### Tools

* VS Code
* Git
* GitHub

---

## Project Structure

```text
AgriAssist/
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── dashboard.css
│   │
│   └── images/
│       └── farm.jpg
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── weather.html
│   ├── crops.html
│   ├── fertilizer.html
│   └── market.html
│
├── app.py
├── database.db
├── requirements.txt
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AgriAssist.git
cd AgriAssist
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install flask requests flask_sqlalchemy
```

---

## Running the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## Future Enhancements

* AI-Based Crop Disease Detection
* Smart Crop Recommendation System
* Voice Assistant for Farmers
* Soil Analysis Module
* Market Price Prediction
* Mobile Application Integration
* Multi-language Support
* IoT-Based Smart Irrigation

---

## Learning Outcomes

* Web Application Development using Flask
* Database Integration with SQLite
* REST API Integration
* User Authentication
* Responsive UI Design
* Agricultural Technology Solutions

---

## Author

Developed as a Web-Based Agricultural Assistance Platform using Python and Web Technologies.

### Project Title

**Agri Assist – Smart Agriculture Management System**

---

## License

This project is developed for educational and learning purposes.
