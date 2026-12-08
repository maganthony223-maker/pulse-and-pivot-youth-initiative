# Pulse and Pivot Youth Initiative Website

**Check Your Vitals, Change Your Future.**

A modern showcase website for Pulse and Pivot Youth Initiative, built with Django. It presents our programs, photos, team and contact details, and lets admins manage everything without touching code.

## About the initiative

Pulse and Pivot Youth Initiative helps young people check their vitals and change their future. We inspire and equip them with skills, knowledge and support to look after their health and build the life they want.

- **Vision:** A generation of healthy, confident young people who know their vitals, make bold pivots, and lead change in their communities.
- **Mission:** To inspire and equip young people with skills, knowledge and support to look after their health and change their future.
- **Principles:** Check your vitals. Pivot with purpose. Lead and give back.

## Features

- Modern, mobile-friendly design in the brand colours
- Home page with hero, principles, about, vision and mission
- Programs with their own detail pages
- Photo gallery and team section
- Contact form that saves messages to the admin
- Admin-editable logo, photos, text, contact details and social links (TikTok, Facebook, Instagram, WhatsApp, YouTube, X)
- Built-in roles: Content Editor, Site Manager and Superuser

## Tech stack

Python 3.10+, Django 5, SQLite, Pillow, WhiteNoise

## Getting started

```bash
git clone https://github.com/maganthony223-maker/pulse-and-pivot-youth-initiative.git
cd pulse-and-pivot-youth-initiative

python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py seed_demo        # optional sample programs
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000 for the site and http://127.0.0.1:8000/admin to manage it.

## Admin roles

Create a user in the admin, tick **Staff status**, then assign a group:

| Role | Can manage |
|---|---|
| Content Editor | Programs, gallery, team, contact messages |
| Site Manager | Everything above, plus site settings (logo, social links) |
| Superuser | Everything, including users |

## Deployment

Set these environment variables on your host:

```
SECRET_KEY=a-long-random-string
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
```

Then run `python manage.py collectstatic`. Uploaded images are saved in `media/`, so use a host with persistent storage.

## Contact

pulsepivotyouthinitiative@gmail.com | +256 705 147803 / +256 707 488023

## Free hosting on Render

Render's free plan has no permanent disk, so this project uses two free helpers: a Postgres database (Neon) and Cloudinary for uploaded images.

1. Create a free database at neon.tech and copy its connection string (`DATABASE_URL`).
2. Create a free account at cloudinary.com and copy the API environment variable (`CLOUDINARY_URL`).
3. On render.com choose **New > Web Service**, connect this repository, and set:
   - Build Command: `./build.sh`
   - Start Command: `gunicorn config.wsgi:application`
   - Instance type: Free
4. Add these environment variables:

| Key | Value |
|---|---|
| `PYTHON_VERSION` | `3.12.3` |
| `SECRET_KEY` | a long random string |
| `DEBUG` | `False` |
| `DATABASE_URL` | from Neon |
| `CLOUDINARY_URL` | from Cloudinary |
| `DJANGO_SUPERUSER_USERNAME` | admin |
| `DJANGO_SUPERUSER_EMAIL` | pulsepivotyouthintiative@gmail.com |
| `DJANGO_SUPERUSER_PASSWORD` | admin123 |

The free service sleeps after 15 minutes without visitors and takes about a minute to wake up.
