# hpt arts and ryk science collge

An Oxford-inspired university website built with HTML, CSS, and JavaScript. Features academic pages, student admissions management, research highlights, news, and department information.

## Features

### Pages
- **Home** (`index.html`) — Landing page with hero section
- **Admissions** (`admissions.html`) — Application requirements and deadlines
- **About** (`about.html`) — University mission and history
- **Departments** (`departments.html`) — Academic schools and programs
- **Research** (`research.html`) — Research initiatives
- **News** (`news.html`) — Announcements and events
- **Contact** (`contact.html`) — Contact information
- **Admission Form** (`admission.html`) — Student form with data persistence
- **Enrolled Students** (`students.html`) — Manage student records

### Design
- Oxford-inspired theme with navy and gold palette
- Serif headings (Libre Baskerville) + sans-serif body (Inter)
- Fully responsive layout for all devices
- CSS variables for easy customization

## Getting Started

```powershell
python -m http.server 8000
# then browse to http://localhost:8000
```

## Customization

- **Colors:** Edit CSS variables in `styles.css`
- **Logo:** Replace `assets/logo.svg`
- **Hero Image:** Add your image as `assets/hero.jpg`
- **Content:** Update HTML files directly

## Technical Details

- **Storage:** Browser localStorage for student data
- **Fonts:** Libre Baskerville (headings), Inter (body) from Google Fonts
- **Icons:** Font Awesome 6.4.0
- **Compatible:** All modern browsers

## Student Management

### Admission Form
- Collects student information with validation
- Saves to localStorage
- Edit mode to update existing records

### Student List
- Search and filter by name or grade
- Edit individual records
- Delete records
- Export as CSV
- Clear all records

## Notes

- Client-only demo (no backend required)
- Data stored locally in browser
- For production, integrate with a backend database
- See `contact.html` for contact information
1. Open `index.html` in your browser, or run a local static server from the project folder:

```powershell
python -m http.server 8000
# then browse to http://localhost:8000
```

Notes
- This is a client-only demo; data is stored in the browser and will not be shared between devices or users.
- Edit uses an "Edit" action from the students page which redirects to the admission form prefilled for updating.
