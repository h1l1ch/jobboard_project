# 💼 Django Job Board

A **clean, production-minded Job Board** built with **Django 5** and **PostgreSQL/MySQL (or SQLite for dev)**.  
It showcases practical backend skills: listings, search & filters, auth, and an editor flow for posting jobs — ready to extend with applications, resumes, and company dashboards.

---

## ✨ Features

- **Job Listings & Detail Pages**  
  Paginated list, SEO-friendly detail, publication dates, and status.

- **Powerful Search & Filters**  
  Keyword search (title/description), filters by location, category, type (Full-time/Part-time/Remote).

- **Authentication & Roles**  
  Signup, login/logout. Employers can post/edit their jobs; users can browse and save.

- **Admin-Friendly**  
  Django Admin with list filters, search, and inline editing.

- **Clean Architecture**  
  Separate apps (e.g., `jobs`, `accounts`), reusable templates, clear URL structure.

> Roadmap (planned): Applications, resume upload, company profiles, saved jobs, email alerts, API (DRF), and CI/CD.

---

## 🧱 Tech Stack

| Layer     | Tech                               |
|----------:|------------------------------------|
| Backend   | Django 5 (Python 3.12+)            |
| DB        | PostgreSQL / MySQL / SQLite (dev)  |
| Auth      | Django auth                        |
| UI        | Django Templates + Bootstrap       |
| Email     | SMTP / ConsoleEmailBackend (dev)   |
| Deploy    | TBD (Render / Railway / Docker)    |

---

## 🚀 Quickstart

```bash
# 1) Clone the repo
git clone https://github.com/h1l1ch/job-board.git
cd job-board

# 2) Create & activate a virtualenv
python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # macOS/Linux

# 3) Install dependencies
pip install -r requirements.txt

# 4) Environment variables
cp .env.example .env             # or create .env manually

# 5) Migrate & run
python manage.py migrate
python manage.py runserver
