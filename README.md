# 💼 Job Board — Django Project

A fully functional job posting and search platform built with **Django**, **Python**, and **SQL**.  
It allows employers to post jobs, and job seekers to browse, search, and apply easily — all within a secure, modern web application.

---

## 🚀 Features

### 👨‍💼 For Employers
- Create an employer profile  
- Post, edit, and manage job listings  
- View applicants for each job  
- Mark positions as filled or active  

### 👨‍🔧 For Job Seekers
- Create a personal profile  
- Browse jobs by category, keyword, or company  
- Apply directly to job postings  
- Save favorite listings for later  

### ⚙️ Platform Features
- Authentication system (login/register/logout)  
- Responsive design with Bootstrap  
- Pagination, search filters, and sorting  
- Admin panel for managing all data  
- Clean URL structure and secure form handling  

---

## 🧩 Tech Stack

| Layer | Technology |
|-------|-------------|
| **Backend** | Django 5.x, Python 3.11 |
| **Database** | SQLite / PostgreSQL |
| **Frontend** | HTML5, CSS3, Bootstrap 5 |
| **Version Control** | Git, GitHub |
| **Environment** | Virtualenv |
| **Deployment (future)** | Render / Railway / DigitalOcean |

---

## 📂 Project Structure

jobboard_project/
│
├── jobboard/ # Main Django app
├── templates/ # HTML templates
├── static/ # CSS, JS, images
├── venv/ # Virtual environment (excluded from Git)
├── manage.py
└── README.md

## ⚡ Setup Instructions

1️⃣ Clone the Repository
```bash
git clone https://github.com/h1l1ch/jobboard_project.git
cd jobboard_project

2️⃣ Create and Activate a Virtual Environment
python -m venv venv
venv\Scripts\activate  # On Windows
source venv/bin/activate  # On macOS/Linux

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Apply Migrations
python manage.py migrate

5️⃣ Run the Server
python manage.py runserver

🧠 Learning Objectives
This project demonstrates:
Mastery of Django models, views, and templates
Use of authentication, sessions, and forms
Clean and modular structure for scalable web apps
Integration of search and pagination
Professional Git and GitHub workflow

🧑‍💻 Author

Philip (@h1l1ch)
Curious and disciplined backend developer with a strong conceptual grasp of Django, Python, and SQL.
Eager to grow into advanced roles and contribute to purposeful, user-centered software.

📜 License
This project is open-source and available under the MIT License.
