# Student Admission System — HPT Arts & RYK Science College

A full-stack Flask web application for student admissions at HPT Arts & RYK Science College, Gangapur Road, Nashik – 422 013, Maharashtra (SPPU affiliated).

## Project Structure

```
/
├── app.py                  ← Flask application (routes, models, API)
├── requirements.txt        ← Python dependencies
├── templates/              ← Jinja2 HTML templates
│   ├── index.html
│   ├── about.html
│   ├── admissions.html
│   ├── admission.html      ← Admission form (POST → SQLite)
│   ├── departments.html
│   ├── contact.html        ← Contact form (POST → SQLite)
│   ├── admin_login.html    ← Admin login (server-side session)
│   ├── admin_dashboard.html← Admin dashboard (fetch /api/students)
│   ├── student_login.html  ← Student register/login (Flask API)
│   ├── research.html
│   ├── 404.html
│   └── 500.html
├── static/
│   ├── styles.css
│   ├── script.js
│   └── assets/             ← logo.svg, hero-bg.svg
├── instance/
│   └── college.db          ← SQLite database (auto-created)
└── student-admission-system/ ← Legacy static files (not served by Flask)
```

## Tech Stack

- **Backend:** Flask 3.0 + Python 3.11
- **Database:** SQLite via Flask-SQLAlchemy
- **Frontend:** HTML/CSS/JavaScript (Jinja2 templates)
- **Auth:** Flask sessions (admin) + DB accounts (students)
- **Design:** Navy (#1a2849) + Gold (#b8860b), Libre Baskerville headings

## Database Models

| Model | Table | Key Fields |
|---|---|---|
| `AdmissionApplication` | `admission_applications` | student_id, name, course, stream, status, percentage10/12 |
| `ContactMessage` | `contact_messages` | name, email, subject, message |
| `StudentAccount` | `student_accounts` | name, email, student_id, dob, password |

## Routes

| Method | URL | Description |
|---|---|---|
| GET | `/` | Home page |
| GET | `/about` | About page |
| GET | `/admissions` | Admissions info |
| GET | `/departments` | Departments |
| GET | `/contact` | Contact page |
| POST | `/contact` | Submit contact message |
| GET | `/admission` | Admission form |
| POST | `/admission` | Submit application → returns `{studentId}` |
| GET/POST | `/admin-login` | Admin login (admin/admin123) |
| GET | `/admin-dashboard` | Admin dashboard (session protected) |
| GET | `/admin/logout` | Logout admin |
| GET | `/api/students` | JSON: all applications |
| POST | `/api/students/<id>/status` | Update application status |
| DELETE | `/api/students/<id>` | Delete application |
| GET | `/api/stats` | Dashboard statistics |
| GET | `/api/export/csv` | Download students as CSV |
| GET | `/student-login` | Student login/register page |
| POST | `/student/register` | Register student account |
| POST | `/student/login` | Student login → session |
| GET | `/student/logout` | Logout student |

## Running the App

```bash
python3 app.py
```

Visit `http://localhost:5000`

## Admin Credentials

- **Username:** `admin`
- **Password:** `admin123`

## Deployment

Configured as a **Flask** deployment. Run command: `python3 app.py`
