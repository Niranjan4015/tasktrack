# TaskTrack – Secure Task Dashboard

TaskTrack is a full-stack web application that provides secure authentication and a personal task dashboard. It allows users to register, log in, and manage their tasks through a clean and modern UI backed by a scalable API.

---

## 🚀 Features

- User registration & login
- Password hashing
- JWT based authentication
- Protected dashboard
- Create & view tasks
- Responsive modern UI
- RESTful backend APIs
- Database persistence

---

## 🛠 Tech Stack

**Backend**
- FastAPI
- SQLite
- JWT Authentication

**Frontend**
- HTML, CSS, JavaScript (modern single-page UI)

---

## ⚙️ How to Run the Project

### 1️⃣ Backend
```bash
cd backend
pip install fastapi uvicorn sqlalchemy python-jose
uvicorn main:app --reload
