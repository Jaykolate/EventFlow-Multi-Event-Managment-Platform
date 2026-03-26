# EventFlow 🎟️

A full-stack multi-event management platform built with Django and MongoDB. EventFlow lets organizers create and manage events, sell tickets, and check in attendees via QR code scanning — all in one place.

**Live Demo:** https://eventflow-multi-event-managment-platform.onrender.com

---

## Features

- **Event Discovery** — Browse and search events by title, description, or location
- **User Authentication** — Sign up, login, logout with Django's built-in auth system
- **Event Creation** — Organizers can create events with banner images, date, location, and capacity
- **Ticket Booking** — Authenticated users can book a free ticket (one per user per event)
- **My Digital Wallet** — Attendees can view all their booked tickets with status
- **Organizer Dashboard** — See all hosted events with ticket counts at a glance
- **Attendee Management** — View attendee list and manually toggle check-in status
- **QR Code Scanner** — Camera-based gate scanner for real-time check-in at the venue
- **Cloudinary Image Hosting** — Event banner images stored and served via Cloudinary
- **Responsive UI** — Mobile-friendly design using Bootstrap 5 + DM Sans/DM Serif fonts

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Django |
| Database | MongoDB Atlas (via Djongo) |
| Image Storage | Cloudinary |
| Frontend | Bootstrap 5, HTML/CSS (Django Templates) |
| Static Files | WhiteNoise |
| Deployment | Render (with Gunicorn) |
| QR Scanning | html5-qrcode (JS library) |

---

## Project Structure

```
event_platform/          # Django project folder
│
├── event_platform/      # Project config
│   ├── settings.py      # All settings (DB, Cloudinary, Auth)
│   ├── urls.py          # Root URL config
│   ├── wsgi.py
│   └── asgi.py
│
├── events/              # Main app
│   ├── models.py        # Event & Ticket models
│   ├── views.py         # All view functions
│   ├── urls.py          # App-level URL routing
│   ├── forms.py         # EventForm (ModelForm)
│   └── admin.py         # Django admin config
│
├── templates/
│   ├── events/
│   │   ├── base.html
│   │   ├── event_list.html
│   │   ├── event_detail.html
│   │   ├── create_event.html
│   │   ├── organizer_dashboard.html
│   │   ├── event_manage.html
│   │   ├── my_tickets.html
│   │   └── scanner.html
│   └── registration/
│       ├── login.html
│       └── signup.html
│
├── static/              # CSS, JS, images
├── manage.py
├── requirements.txt
├── Procfile             # For Render deployment
└── .env                 # Secret keys (not committed)
```

---

## Models

### `Event`
| Field | Type | Description |
|---|---|---|
| `organizer` | ForeignKey (User) | The user who created the event |
| `title` | CharField | Event name |
| `description` | TextField | Full event description |
| `location` | CharField | Physical address or online link |
| `date` | DateTimeField | Date and time of the event |
| `capacity` | PositiveIntegerField | Max number of attendees |
| `image` | ImageField | Banner image (stored on Cloudinary) |
| `created_at` | DateTimeField | Auto-set on creation |

### `Ticket`
| Field | Type | Description |
|---|---|---|
| `event` | ForeignKey (Event) | The event this ticket belongs to |
| `attendee` | ForeignKey (User) | The user who booked the ticket |
| `booked_at` | DateTimeField | Auto-set on booking |
| `qr_code_data` | CharField | Unique UUID string for QR scanning |
| `is_checked_in` | BooleanField | Whether the attendee has been scanned in |

---

## URL Routes

| URL | View | Description |
|---|---|---|
| `/` | `event_list` | Homepage — all events with search |
| `/event/new/` | `create_event` | Create a new event (auth required) |
| `/event/<id>/` | `event_detail` | Event detail + booking button |
| `/event/<id>/book/` | `book_ticket` | POST to book a ticket |
| `/dashboard/` | `organizer_dashboard` | Organizer's event list |
| `/event/manage/<id>/` | `event_manage` | Attendee list + check-in toggles |
| `/ticket/toggle/<id>/` | `toggle_checkin` | Flip check-in status manually |
| `/wallet/` | `my_tickets` | Attendee's booked tickets |
| `/scanner/<event_id>/` | `scanner_view` | QR scanner page (organizer only) |
| `/api/checkin/<qr_data>/` | `checkin_api` | POST API called by the scanner JS |
| `/accounts/signup/` | `signup` | Register a new account |
| `/accounts/login/` | Django built-in | Login page |
| `/accounts/logout/` | Django built-in | Logout (POST) |

---

## Setup & Installation

### Prerequisites
- Python 3.10+
- MongoDB Atlas account
- Cloudinary account

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/eventflow.git
cd eventflow
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create `.env` file
Create a `.env` file in the root directory:
```env
SECRET_KEY=your_django_secret_key_here
DEBUG=True
MONGO_URL=mongodb+srv://username:password@cluster.mongodb.net/
CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret
```

### 5. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a superuser (for Django admin)
```bash
python manage.py createsuperuser
```

### 7. Run the development server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000`

---

## Deployment on Render

### `Procfile`
```
web: gunicorn event_platform.wsgi
```

### Environment Variables on Render
Set all the same variables from your `.env` file in the Render dashboard under **Environment**:
- `SECRET_KEY`
- `DEBUG` → set to `False`
- `MONGO_URL`
- `CLOUDINARY_CLOUD_NAME`
- `CLOUDINARY_API_KEY`
- `CLOUDINARY_API_SECRET`

### Build Command
```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

---

## Known Limitations

- No email verification on signup
- All events are free (no payment integration)
- QR code is text-based UUID — not rendered as an actual scannable image for attendees
- `djongo` has limited support for Django 4+ — consider migrating to `djongo` alternatives like `django-mongodb-backend` if DB issues arise

---

## Screenshots

| Page | Description |
|---|---|
| Event List | Homepage showing all events in a card grid |
| Event Detail | Full event info with booking sidebar |
| Organizer Dashboard | Lists all hosted events with ticket counts |
| My Wallet | Attendee's ticket list with check-in status |
| Gate Scanner | Camera-based QR scanner for check-in |

---

## Author

Built by **Jay** · 2026  
Stack: Django + MongoDB + Cloudinary + Bootstrap 5