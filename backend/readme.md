# Sarkhan E-Commerce API

Cloud-based E-Commerce REST API developed with FastAPI, JWT Authentication, SQLite, and AI-based threat detection.

---

## Project Description

This project is a fully functional backend system for an e-commerce platform.  
It includes user authentication, product management, purchase system, request logging, and AI-powered threat analysis.

The API was developed using FastAPI and follows REST architecture principles.

---

## Features

- User registration and login
- JWT Authentication
- Product management system
- Purchase/order system
- Request logging middleware
- AI threat detection using Brain.js
- Swagger API documentation
- SQLite database integration
- Automated tests with Pytest

---

## Technologies Used

### Backend
- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT (python-jose)
- Passlib
- Pytest

### AI Detection
- Node.js
- Brain.js

---

## Project Structure

```bash
sarkhan-ecommerce/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── middleware/
│   │   ├── tests/
│   │   ├── logs/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── auth.py
│   │   └── database.py
│   │
│   └── README.md
│
├── ai-detector/
│   ├── train.js
│   ├── detect.js
│   └── model.json
│
└── requirements.txt
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/sarkhan-ecommerce.git
cd sarkhan-ecommerce
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run FastAPI server

```bash
uvicorn app.main:app --reload
```

---

## API Documentation

Swagger UI:

```bash
http://127.0.0.1:8000/docs
```

---

## Example Endpoints

### User Register

```http
POST /users/register
```

### User Login

```http
POST /users/login
```

### Create Product

```http
POST /products/
```

### Get Products

```http
GET /products/
```

### Create Purchase

```http
POST /purchases/
```

### Threat Report

```http
GET /security/threat-report
```

---

## AI Threat Detection

The project includes a simple neural network model built using Brain.js.

The AI system analyzes request logs and detects suspicious activity such as:
- Failed login attempts
- Unknown routes
- Abnormal request behavior

---

## Future Improvements

- Docker support
- PostgreSQL integration
- Admin dashboard
- Payment gateway
- Email verification
- Auto-block suspicious IP addresses

---

## Author

Developed by Sarkhan