# BookMyTest.co.ke Backend

A Django REST API powering **BookMyTest.co.ke** — a web platform for booking medical lab tests in Kenya. Built for solo execution, lean MVP rollout, and seamless integration with a Next.js frontend.

---

## 🚀 Features

- Lab creation & listing
- Test bookings with patient info, lab, date, and status
- JSON API endpoints for frontend integration
- Modular apps (`labs`, `bookings`) for clean scale-up
- PostgreSQL-ready for Railway or Render deployment

---

## 📦 Repo Structure

bookmytest_backend/ ├── manage.py ├── bookmytest_backend/ # Project settings │ └── settings.py ├── labs/ # Lab profiles │ ├── models.py │ ├── serializers.py │ ├── views.py │ └── urls.py ├── bookings/ # Test bookings │ ├── models.py │ ├── serializers.py │ ├── views.py │ └── urls.py └── requirements.txt


---

## 🛠️ Quickstart (Local Dev)

```bash
# Clone and setup virtual env
git clone https://github.com/<your-username>/bookmytest_backend.git
cd bookmytest_backend
python -m venv venv && source venv/bin/activate

# Install packages
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start server
python manage.py runserver
