# LearnEra — Coursera-Inspired Online Learning Portal (Django Project)

## 1. Project Title
**LearnEra — Online Learning Portal** (Coursera-Inspired Multi-Page Django Web Application)

## 2. Student Details
Divyaratan Singh Chandel  2502140126
Dev Chauhan 2502140022
Aishwarya Bajpai 2502140010
Shiv Kuriyal 2502140074
Dhruv Singla 2502140111

## 3. Project Objective
To build a structured, multi-page Django web application using MVT (Model-View-Template) architecture, URL routing, dynamic routing, template inheritance, template filters and loops, static files (CSS, JS, SVG images), SQLite ORM models, Django Admin customization, and HTML POST forms with CSRF protection and server-side validation.

## 4. Website Theme / Reference
- **Theme:** Online Learning Portal inspired by **Coursera**.
- **Design Reference:** Clean academic blue (`#0056D2`), white course cards, structured search and category navigation, syllabus-driven course detail pages, and consistent header/footer layout.
- **Branding Note:** Uses original branding (**LearnEra**), original partner names, and custom local SVG graphics so no copyrighted third-party logos or assets are reused.

## 5. Features and Page Descriptions
| Page | URL Route | Description |
| :--- | :--- | :--- |
| **Home Page** | `/` | Hero banner, search bar, partner strip, clickable category cards, featured popular courses, and quick-start courses (`duration_weeks <= 4`). |
| **Courses Catalog (Content Page A)** | `/courses/` | Displays all courses from SQLite with GET search (`q`), category filter, level filter, and sorting (`popular` or `shortest`). |
| **Course Details (Content Page B)** | `/course/<int:id>/` | Dynamic route displaying a single course's overview, instructor, partner, rating, duration, weekly syllabus (`\|linebreaks`), enrollment CTA, and related courses. |
| **Categories (Content Page C)** | `/categories/` | Overview of all learning tracks with course counts, top course links, and direct category catalog links. |
| **About & Help (Content Page D)** | `/about/` | Platform overview, navigation guide, and project scope information. |
| **Login Page** | `/login/` | POST form with `{% csrf_token %}`, email/username and password inputs, server-side required/length validation, error/success alerts, and links to Sign Up and Home. |
| **Sign Up Page** | `/signup/` | POST form with `{% csrf_token %}`, full name, email, password, and confirm password inputs, server-side validation (empty check, `@` email check, password length, password match check), and links to Login and Home. |
| **Admin Panel** | `/admin/` | Customized `CourseAdmin` with `list_display`, `search_fields`, and `list_filter`. |

## 6. Navigation Flow
- **Home (`/`)** &rarr; Search bar or **Explore Courses** &rarr; **Courses Catalog (`/courses/`)**
- **Home (`/`)** &rarr; Click a Category card &rarr; **Courses Catalog (`/courses/?category=...`)**
- **Home (`/`)** or **Courses (`/courses/`)** &rarr; Click any Course card &rarr; **Course Details (`/course/<int:id>/`)**
- **Course Details (`/course/<int:id>/`)** &rarr; **Sign Up to Enroll** &rarr; **Sign Up (`/signup/`)**
- **Header / Footer** &rarr; **Log In (`/login/`)** &harr; **Sign Up (`/signup/`)**
- **Every Page** &rarr; Click **LearnEra** logo or **Home** link &rarr; **Home (`/`)**

## 7. Technologies Used
- **Backend:** Python 3, Django (MVT architecture, ORM, Admin)
- **Database:** SQLite (`db.sqlite3`)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Django Template Language (DTL)

## 8. Django Project Structure
```text
Coursera-clone-webdev2-sem3/
├── manage.py
├── seed_data.py
├── db.sqlite3
├── coursera_site/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── courses/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── migrations/
│       └── 0001_initial.py
├── templates/
│   ├── base.html
│   ├── navbar.html
│   ├── footer.html
│   ├── home.html
│   ├── courses.html
│   ├── course_detail.html
│   ├── categories.html
│   ├── about.html
│   ├── login.html
│   └── signup.html
└── static/
    ├── css/
    │   └── style.css
    ├── js/
    │   └── script.js
    └── images/
        ├── hero_learning.svg
        ├── course_data_science.svg
        ├── course_web_dev.svg
        ├── course_ai.svg
        ├── course_cloud.svg
        └── course_design.svg
```

## 9. How to Run the Project
1. Activate your virtual environment (if using one) and ensure Django is installed:
   ```bash
   pip3 install django
   ```
2. Apply migrations (and optionally seed initial courses if starting from a fresh database):
   ```bash
   python3 manage.py makemigrations
   python3 manage.py migrate
   python3 seed_data.py
   ```
3. *(Optional)* Create a superuser to access Django Admin at `/admin/`:
   ```bash
   python3 manage.py createsuperuser
   ```
4. Start the Django development server:
   ```bash
   python3 manage.py runserver
   ```
5. Open `http://127.0.0.1:8000/` in your web browser.

## 10. Screenshots & Screen Recording
All submission media files are included in [`recording_and_screenshots/`](recording_and_screenshots/):
- **Screen Recording:** `recording_and_screenshots/Screen Recording 2026-11-29 at 6.20.00 PM.mov`
- **Categories Page Screenshot:** `recording_and_screenshots/Screenshot 2026-11-29 at 6.21.15 PM.png`
- **Courses Catalog Screenshot:** `recording_and_screenshots/Screenshot 2026-11-29 at 6.21.25 PM.png`
- **Categories View Screenshot:** `recording_and_screenshots/Screenshot 2026-11-29 at 6.21.39 PM.png`
- **Sign Up Page Screenshot:** `recording_and_screenshots/Screenshot 2026-11-29 at 6.21.59 PM.png`

## 11. Known Limitations / Future Improvements
- **Authentication Scope:** In accordance with Lectures 6–17, the **Login** and **Sign Up** forms are **demonstration-only**: they use `POST`, `{% csrf_token %}`, and server-side validation (required fields, email check, password length, and confirm-password matching) without storing plain-text passwords or enabling session-based authentication (`django.contrib.auth`). They should not be treated as production authentication.
- **Future Improvements:** Add `django.contrib.auth` login/registration, persistent user course enrollments, and user progress tracking.
