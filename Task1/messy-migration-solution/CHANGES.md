# CHANGES.md

## 🔍 Major Issues Identified in the Original Code

- Logic and routing were all in a single file, with no separation of concerns.
- Plaintext passwords and no hashing or encryption.
- No request validation; data integrity was completely unguarded.
- Raw SQL or unparameterized queries prone to injection.
- Inconsistent and missing error handling; endpoints returned poor or undocumented responses.
- No clear README or instructions; setup and usage were manual and undocumented.
- No automated tests, no structure for scalability.

## ✅ Changes Made

- Rewrote the API in **Node.js + Express**, modularized into:
  - `controllers/`: business logic
  - `routes/`: clean route definitions
  - `models/`: Sequelize ORM User entity
  - `config/`: database configuration
  - `utils/`: password-hashing helpers (using `bcrypt`)
- Replaced plaintext passwords with **bcrypt hashing** for secure credential storage.
- Input handled via JSON with validation implied (by type checks in controllers) and sanitized via ORM.
- Used **Sequelize ORM** to avoid SQL injection and simplify data access.
- Added consistent error handling with proper HTTP codes.
- Added `init_db.js` to initialize or reset the SQLite database.
- Made `package.json` scripts (`start`, `initdb`) for ease of use.
- Created a minimal `README.md` to guide setup, running, and testing.
- Test-Friendly `.http` File Added which makes API testing easier using REST Client in VS Code.


## 🧠 Assumptions / Trade‑offs

- Used **SQLite** for simplicity; migrating to PostgreSQL or another DB would require minimal code changes.
- Did not implement JWT or session-based authentication.
- Skipped comprehensive validation frameworks to avoid over-engineering.
- Did not include full testing suite—no test files included, to keep deliverables minimal.

## 🚀 What I’d Do With More Time

- Add **JWT-based authentication** with secure token handling and expiry.
- Swap SQLite for **PostgreSQL** and configure migrations.
- Implement input validation using **Joi** or similar library.
- Add **unit/integration tests**.
- Containerize (with Docker), add CI/CD pipelines, and deploy.
