# Student Admission System

A static university website for "HPT Arts and RYK Science College" with student admission functionality.

## Project Structure

- `student-admission-system/` — All website files
  - `index.html` — Home page
  - `admissions.html` / `admission.html` — Admissions info and form
  - `about.html` — About the college
  - `departments.html` — Departments listing
  - `research.html` — Research page
  - `contact.html` — Contact page
  - `students.html` — Admin dashboard for managing student records
  - `styles.css` — Shared stylesheet
  - `script.js` — Client-side logic (form handling, localStorage for student records)
  - `assets/` — SVG logo and hero background

## Tech Stack

- Pure static HTML/CSS/JavaScript (no build step)
- Student data stored in browser `localStorage`
- Fonts via Google Fonts; icons via Font Awesome CDN

## Running Locally

```bash
python3 -m http.server 5000 --directory student-admission-system --bind 0.0.0.0
```

Visit `http://localhost:5000`

## Deployment

Configured as a **static** deployment with `publicDir: student-admission-system`.
