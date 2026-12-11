# MediBook — Doctor Appointment Booking System

A Django web application for booking and managing doctor appointments, with separate Patient, Doctor, and Admin portals.

## Quick Start on Any Laptop

By default, MediBook uses **SQLite** (no external database server required), so you can clone and run it in a few terminal commands.

### 1. Clone the repository
```bash
git clone https://github.com/v1ckyP/Doc-appointment.git
cd Doc-appointment
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies, migrate database, and seed sample data
```bash
pip install -r requirements.txt
python manage.py migrate
python seed_data.py
```

*(Optional)* Create an admin superuser to manage doctors and link doctor login accounts at `/admin/`:
```bash
python manage.py createsuperuser
```

### 4. Start the server
```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

---

## Sample Accounts (created by `seed_data.py`)

- **Patients:** `patient1`, `patient2`, `patient3` (password: `Patient@12345`)
- **Doctors:** Create a user in `/admin/` under **Users**, then link it in **Doctors** -> **Doctor login**, and sign in at `/doctors/login/`.

---

## Optional: Using MySQL Instead of SQLite

If you want to connect to a local MySQL database (`medibook_db`):

1. Install the MySQL driver:
   ```bash
   pip install -r requirements-mysql.txt
   ```
2. Copy `.env.example` to `.env` and fill in your `MEDIBOOK_DB_PASSWORD` (and other DB settings if needed), or set environment variables directly in your terminal:
   ```powershell
   $env:MEDIBOOK_DB_PASSWORD = "your_mysql_password"
   ```
3. Run migrations and start the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

When `MEDIBOOK_DB_PASSWORD` (or `MEDIBOOK_DB_ENGINE=mysql`) is set, Django automatically switches to MySQL; otherwise it uses local SQLite.
