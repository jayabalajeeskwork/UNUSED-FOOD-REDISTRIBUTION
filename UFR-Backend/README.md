# UFR Backend

## 1. Create MySQL database
Run in MySQL:
```sql
CREATE DATABASE ufr_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## 2. Configure environment
Copy `.env.example` to `.env` and enter your MySQL password. Do not commit `.env`.

## 3. Install and run
```bash
python -m venv tharunvenv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations accounts restaurants volunteers donations deliveries
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Use the Django superuser for initial administration. For the first setup, create the superuser and then set its role to `ADMIN` in Django admin or use the Django shell:
```python
from apps.accounts.models import User
u = User.objects.get(username="your-admin-username")
u.role = "ADMIN"
u.status = "ACTIVE"
u.save()
```

## Notes
- Registration creates PENDING accounts. Admin approval is required before login.
- Profile models are separate from the common login User model.
- This is a starter implementation. Registration profile details and document upload endpoints, donation creation UI, notifications, analytics, automated expiry processing and production security hardening are the next development tasks.
- Never store Aadhaar numbers in this starter. Add a lawful, consent-based verification workflow only if genuinely required.
