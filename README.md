# AssignmentPortal

Week 1 Django project initialization and modular folder structure for the **AssignmentPortal** platform.

## Project Structure

- `config/` — Django project settings, root URL configuration, WSGI, and ASGI entry points.
- `content/` — **[Public Website]** Home, services, and pricing pages.
- `customers/` — **[User Panel]** Customer account management (planned fields: full name, email, password via Django auth, contact number).
- `orders/` — **[User Panel]** Assignment order submission and tracking.
- `dashboard/` — **[Web Admin]** Central admin dashboard managing customers, orders, payments, enquiries, services, and pricing.
- `payments/` — **[Web Admin]** Payment tracking and invoice management.
- `contact/` — **[Web Admin]** Contact enquiries and responses.
- `templates/` — Shared base layout (`base.html`) and reusable partials (`includes/`).
- `static/` — Static assets (`css/`, `js/`, `images/`).
- `media/` — Uploaded media root (contents ignored by Git except `.gitkeep`).

## Local Setup

1. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Create your local environment file from the template:
   ```powershell
   Copy-Item .env.example .env
   ```
   Generate a secure `DJANGO_SECRET_KEY` and set it inside `.env`:
   ```powershell
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```
4. Apply database migrations:
   ```powershell
   python manage.py migrate
   ```
5. Run checks and tests:
   ```powershell
   python manage.py check
   python manage.py test
   ```
6. Start the development server:
   ```powershell
   python manage.py runserver
   ```
   Open `http://127.0.0.1:8000/` in your browser.

## Environment & Security Notes

- Do **not** commit `.env`, `db.sqlite3`, `venv/`, `staticfiles/`, uploaded files in `media/`, passwords, or secret keys.
- `config/settings.py` reads `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, and `DJANGO_ALLOWED_HOSTS` from environment variables (or a local `.env` file).
