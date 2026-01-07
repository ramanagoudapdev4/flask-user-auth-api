# Flask User Authentication API

A beginner-friendly, corporate-style **Flask REST API** implementing **JWT authentication**, **user management**, and **secure access control**.

This project is suitable for:
- Freshers
- Junior backend developers
- Interview preparation
- Learning real-world Flask project structure

---

## 🚀 What This Project Does

- User Registration
- User Login with JWT
- Secure password hashing
- JWT-protected APIs
- Users can:
  - View their own profile
  - Update or delete only their own account
- SQLite database for easy local setup
- Clean separation of routes, services, and models

---

## 🛠 Tech Stack

- Python 3
- Flask
- Flask-SQLAlchemy
- Flask-JWT-Extended
- SQLite
- Git & GitHub

---

## 📂 Project Structure

```text
flask-user-auth-api/
│
├── app/
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py
│   │
│   ├── routes/
│   │   ├── auth.py
│   │   └── users.py
│   │
│   ├── services/
│   │   └── user_service.py
│   │
│   ├── extensions.py
│   └── __init__.py
│
├── instance/
│   └── db.sqlite3        # Local DB (ignored in git)
│
├── run.py
├── requirements.txt
├── .gitignore
└── README.md
🧑‍💻 Prerequisites
Make sure the following are installed on your system:

Python 3.10 or above

Git

VS Code (recommended)

Check Python version:

bash
Copy code
python --version
⚙️ Step-by-Step Setup (For Freshers)
1️⃣ Clone the Repository
bash
Copy code
git clone https://github.com/<your-username>/flask-user-auth-api.git
cd flask-user-auth-api
2️⃣ Create Virtual Environment
bash
Copy code
python -m venv venv
3️⃣ Activate Virtual Environment
Windows

bash
Copy code
venv\Scripts\activate
Linux / macOS

bash
Copy code
source venv/bin/activate
You should see (venv) in terminal.

4️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
▶️ Run the Application
bash
Copy code
python run.py
Server will start at:

text
Copy code
http://127.0.0.1:5001
🔐 Authentication Flow
Register User
arduino
Copy code
POST /auth/register
Request Body:

json
Copy code
{
  "name": "Raman",
  "email": "raman@test.com",
  "password": "password123"
}
Login
bash
Copy code
POST /auth/login
Request Body:

json
Copy code
{
  "email": "raman@test.com",
  "password": "password123"
}
Response:

json
Copy code
{
  "access_token": "JWT_TOKEN"
}
Use JWT Token
Add header in Postman:

makefile
Copy code
Authorization: Bearer <JWT_TOKEN>
📌 API Endpoints
Auth APIs
Method	Endpoint	Description
POST	/auth/register	Register user
POST	/auth/login	Login & get JWT

User APIs (JWT Required)
Method	Endpoint	Description
GET	/users	Get all users
GET	/users/me	Get logged-in user
GET	/users/<id>	Get user by ID
PUT	/users/<id>	Update own account
DELETE	/users/<id>	Delete own account

🔒 Security Highlights
Passwords are hashed, not encrypted

JWT tokens expire automatically

Users cannot modify other users

Sensitive fields hidden from normal users

Ready for role-based access control

🧪 Testing Using Postman
Open Postman

Select HTTP method

Enter API URL

Add JSON body if required

Add JWT token in headers