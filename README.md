# WebNova Studio Website

A responsive dark-neon agency website with a Flask backend, SQLite inquiry form, and password-protected admin dashboard.

## Requirements
- Python 3.10 or newer

## Run on Windows (PowerShell)
```powershell
cd path\to\WebNova_Studio_Website
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Admin dashboard
- URL: http://127.0.0.1:5000/admin
- Username: `admin`
- Password: `ChangeMe123!`

Change the default credentials before public deployment by setting environment variables:
- `ADMIN_USERNAME`
- `ADMIN_PASSWORD`
- `SECRET_KEY`

PowerShell example:
```powershell
$env:ADMIN_USERNAME="your-admin-name"
$env:ADMIN_PASSWORD="use-a-strong-unique-password"
$env:SECRET_KEY="use-a-long-random-secret"
python app.py
```

## Before publishing
1. Replace the demo portfolio cards with your real work and label demo projects honestly.
2. Confirm the contact email and Instagram account are yours.
3. Add a real WhatsApp number in `templates/index.html` by replacing `919999999999`.
4. Set strong admin credentials and `SECRET_KEY`.
5. Deploy the Flask app to a Python hosting provider and connect your domain.
6. This starter is for development; use HTTPS, secure environment variables, and production WSGI hosting before handling real customer data.

The contact form stores inquiries in `webnova.db` in this project folder. It does not automatically email you.
