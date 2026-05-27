# Weltinai Financial Systems — Django + MySQL

A complete, production-ready Django web application for managing bureau de change operations and customer transfer records, with full English/French bilingual support and a MySQL online database backend.

---

## Features

| Module | Description |
|---|---|
| **Login / Auth** | Django session-based authentication, back-button cache prevention, 8-hour session timeout |
| **Bureau Control V16** | 10 panels: Dashboard, Issue Code, Transfer Registry, Cash Inflow, Difference Finder, Daily Details, Daily Closing, Audit Ledger, Reports, Settings |
| **Transfer System** | Customer balance tracking, credit settlement, statement/PDF, CSV export, backup/import |
| **EN / FR Language** | Full bilingual UI — all labels, buttons, tables, alerts translate instantly via cookie |
| **MySQL Backend** | All data stored in a remote MySQL database (configurable via `.env`) |
| **PIN Protection** | Delete, reset, and backup operations require a PIN |

---

## Quick Start

### 1. Prerequisites

- Python 3.10+
- MySQL 8.0+ server (local or remote — e.g. PlanetScale, Railway, AWS RDS, DigitalOcean Managed DB)
- `mysqlclient` system library:
  ```bash
  # Ubuntu / Debian
  sudo apt-get install python3-dev default-libmysqlclient-dev build-essential

  # macOS (Homebrew)
  brew install mysql-client
  export PKG_CONFIG_PATH="$(brew --prefix mysql-client)/lib/pkgconfig"
  ```

### 2. Clone & Install

```bash
cd weltinai_django
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env with your MySQL credentials and secret key
```

Generate a secure Django secret key:
```bash
python3 -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 4. Create MySQL Database

Connect to your MySQL server and run:
```sql
CREATE DATABASE weltinai_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'weltinai_user'@'%' IDENTIFIED BY 'strong_password';
GRANT ALL PRIVILEGES ON weltinai_db.* TO 'weltinai_user'@'%';
FLUSH PRIVILEGES;
```

### 5. Run Migrations

```bash
python manage.py migrate
```

### 6. Create Admin User

```bash
python manage.py createsuperuser
```

This creates your login credentials for the web portal.

### 7. Collect Static Files (Production)

```bash
python manage.py collectstatic
```

### 8. Run Development Server

```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

---

## URL Structure

| URL | Description |
|---|---|
| `/login/` | Login page |
| `/logout/` | Logout (destroys session) |
| `/` | Bureau Control (requires login) |
| `/transfer-system/` | Transfer System (requires login) |
| `/admin/` | Django admin panel |
| `/api/bureau/get_data/` | Bureau data API (GET) |
| `/api/bureau/save_data/` | Bureau save API (POST) |
| `/api/bureau/delete_record/` | Delete with PIN (POST) |
| `/api/bureau/reset/` | Reset system with PIN (POST) |
| `/api/transfer/get_records/` | Transfer records API (GET) |
| `/api/transfer/save_record/` | Save single record (POST) |
| `/api/transfer/update_record/` | Update record (POST) |
| `/api/transfer/delete_record/` | Delete record (POST) |
| `/api/transfer/delete_all/` | Delete all records (POST) |
| `/api/transfer/bulk_save/` | Bulk import (POST) |
| `/api/backup/status/` | Backup file status (GET) |
| `/api/backup/download/<system>/` | Download backup JSON (GET) |
| `/api/backup/delete/` | Delete backup files (POST) |

---

## Database Models

### Bureau App

| Model | Purpose |
|---|---|
| `BureauSettings` | Single-row: opening balances (USD/RMB/Digital) + WTN sequence |
| `TransferCode` | Issued payout codes with sender/receiver/amount/currency/rate |
| `DepotPayment` | Settled depot/payout lines |
| `LedgerEntry` | Full audit ledger (all money movements) |
| `DailyClosing` | Physical vs expected USD/RMB cash counts |

### Transfer App

| Model | Purpose |
|---|---|
| `TransferRecord` | Customer transactions with credit settlement JSON |

---

## Language Switching

The language is stored in a browser cookie (`django_language`). Clicking **EN** or **FR** in the navbar sets the cookie and reloads the page. The `translations_json` context processor injects the full translation dictionary into every template.

To add a new language:
1. Add entries to `TRANSLATIONS` in `weltinai/context_processors.py`
2. Add a language button in the navbar templates

---

## Production Deployment

### Using Gunicorn + Nginx

```bash
# Start Gunicorn
gunicorn weltinai.wsgi:application --bind 0.0.0.0:8000 --workers 3

# Nginx config (simplified)
server {
    listen 80;
    server_name yourdomain.com;

    location /static/ {
        alias /path/to/weltinai_django/staticfiles/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Environment Variables for Production

```
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
DJANGO_SECRET_KEY=<50-char random string>
DB_HOST=<your-remote-mysql-host>
DB_NAME=weltinai_db
DB_USER=weltinai_user
DB_PASSWORD=<strong password>
```

---

## Security Notes

- Change `DELETE_PIN`, `RESET_PIN`, and `BACKUP_DELETE_PIN` in `.env`
- Set `DEBUG=False` in production
- Use HTTPS in production (configure `SESSION_COOKIE_SECURE=True` in settings)
- Rotate `DJANGO_SECRET_KEY` periodically

---

## Default Login Credentials

After running `createsuperuser`, use the username/password you set.

For testing, you can create additional users via Django admin at `/admin/`.

---

## File Structure

```
weltinai_django/
├── manage.py
├── requirements.txt
├── .env.example
├── README.md
├── weltinai/
│   ├── settings.py          ← MySQL config, session, i18n
│   ├── urls.py              ← Main URL router
│   ├── context_processors.py ← EN/FR translations injected into all templates
│   ├── wsgi.py
│   └── translations.py      ← Full EN/FR dictionary (reference)
├── bureau/
│   ├── models.py            ← BureauSettings, TransferCode, DepotPayment, LedgerEntry, DailyClosing
│   ├── views.py             ← Page + API views
│   ├── urls.py
│   ├── api_urls.py
│   ├── backup_urls.py
│   └── migrations/
├── transfer/
│   ├── models.py            ← TransferRecord
│   ├── views.py             ← Page + API views
│   ├── urls.py
│   ├── api_urls.py
│   └── migrations/
├── templates/
│   ├── registration/
│   │   └── login.html       ← Login page
│   ├── bureau/
│   │   └── bureau.html      ← Bureau Control (10 panels)
│   └── transfer/
│       └── transfer.html    ← Transfer System
└── static/
    └── css/
        └── main.css         ← Shared dark-theme stylesheet
```
