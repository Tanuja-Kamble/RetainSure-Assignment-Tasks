# 🔗 URL Shortener (Flask)

A simple in-memory URL shortening service similar to Bitly or TinyURL, built using Python Flask.

---

## ✅ Features

- Shorten long URLs to a 6-character short code
- Redirect using the short code
- View analytics (clicks + creation time)
- In-memory storage (no external DB needed)
- REST API with test coverage
- `.http` file support (for VS Code REST Client)

---

## 🚀 Installation

### 1. Clone or Download the Repository

```bash
git clone https://github.com/your-username/url-shortener.git
cd url-shortener
```

### 2. Create and Activate Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🛠️ Running the App

```bash
python -m flask --app app.main run
```

Server will run at:  
**http://localhost:5000**

---

## 🧪 Running Tests

```bash
python -m pytest
```

---

## 🔍 REST API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/shorten` | Shorten a URL |
| `GET`  | `/<short_code>` | Redirect to long URL |
| `GET`  | `/api/stats/<short_code>` | Get usage stats |

---

## 🌐 Example Requests using VS Code (`requests.http`)

### 📦 Step 1: Install REST Client Extension
Search for `REST Client` in the VS Code Extensions panel and install it.

### 📝 Step 2: Open `requests.http`
You’ll find a file named `requests.http` in the project root.

### ▶️ Step 3: Send Requests
Click `Send Request` above any block to send it to the running Flask server.

Example usage:

```http
### Shorten a URL
POST http://localhost:5000/api/shorten
Content-Type: application/json

{
  "url": "https://example.com/very/long/path"
}
```

```http
### Redirect using short code (replace `aB3dE9` with real code)
GET http://localhost:5000/aB3dE9
```

```http
### View analytics for a short code
GET http://localhost:5000/api/stats/aB3dE9
```

This makes it easier to test your API directly inside VS Code, without Postman or external tools.

---

## 📁 File Structure

```
url-shortener/
├── app/
│   ├── main.py
│   ├── storage.py
│   ├── utils.py
├── tests/
│   ├── test_main.py
├── requirements.txt
├── README.md
└── requests.http
```

---

## ✅ To-Do (Optional Improvements)

- [ ] Add SQLite persistence
- [ ] Add expiration for links
- [ ] Rate-limiting / abuse prevention
- [ ] Dockerize the app
