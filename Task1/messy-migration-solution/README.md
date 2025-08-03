# User Management API (Node.js + Express)

A refactored user-management REST API built with Node.js, Express, and SQLite (via Sequelize ORM). Secure password storage (`bcrypt`) and well-structured code.

---

## 🛠️ Getting Started

### Prerequisites

- Node.js (v14+ recommended)
- npm (comes with Node.js)

---

### Installation Steps

```bash
# 1. Clone or extract the project
cd user-api-js

# 2. Install dependencies
npm install

# 3. Initialize (or reset) the database
npm run initdb

# 4. Start the application
npm start
# The API runs at http://localhost:5000
```

---

## 📦 Endpoints

| Method | Endpoint        | Description           |
|--------|-----------------|-----------------------|
| GET    | `/`             | Health check          |
| GET    | `/users`        | List all users        |
| GET    | `/user/:id`     | Get user by ID        |
| POST   | `/users`        | Create new user       |
| PUT    | `/user/:id`     | Update user           |
| DELETE | `/user/:id`     | Delete user           |
| POST   | `/login`        | Authenticate user     |

---

## 🔍 Testing with `.http` File in VS Code

You can test all API endpoints using a `.http` file and the **REST Client** extension in VS Code.

### Step-by-step Setup

1. **Install VS Code Extension:**
   - Open Extensions: `Ctrl+Shift+X`
   - Search for **REST Client** by Huachao Mao
   - Click **Install**

2. **Create a File:**  
   Save this as `messy-migration-solution.http` in the root directory.

3. **Paste the Following Code:**

```http
### Health Check
GET http://localhost:5000/

### Create User
POST http://localhost:5000/users
Content-Type: application/json

{
  "name": "alice",
  "password": "secret123"
}

### Get All Users
GET http://localhost:5000/users

### Get User by ID
GET http://localhost:5000/user/1

### Login
POST http://localhost:5000/login
Content-Type: application/json

{
  "name": "alice",
  "password": "secret123"
}

### Update User
PUT http://localhost:5000/user/1
Content-Type: application/json

{
  "name": "alice_updated",
  "password": "newpass"
}

### Delete User
DELETE http://localhost:5000/user/1
```

4. **Click "Send Request"** above any block to execute and view the response in VS Code.

---

## ✅ Features

- Passwords hashed with `bcrypt`
- SQLite used via Sequelize ORM
- Clean MVC project structure
- Simple to test and extend

---

## 📁 Project Structure

```
messy-migration-solution/
├── app.js
├── config/
│   └── database.js
├── controllers/
│   └── userController.js
├── models/
│   └── User.js
├── routes/
│   └── userRoutes.js
├── utils/
│   └── hash.js
├── init_db.js
├── messy-migration-solution.http   <-- (API test script)
├── package.json
└── README.md
└── CHANGES.md <-- (Summary of improvements)


```

---

## 📌 To Improve (Future Scope)

- Add JWT-based authentication
- Add user input validation (e.g. Joi)
- Write unit/integration tests
- Switch SQLite to PostgreSQL
- Containerize with Docker