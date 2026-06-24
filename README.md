# ⚖️ Justice System — AI-Powered Legal Case Management Platform

<p align="center">
  <img src="https://img.shields.io/badge/Django-4.x-green?style=for-the-badge&logo=django" />
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Gemini-AI-orange?style=for-the-badge&logo=google" />
  <img src="https://img.shields.io/badge/Steganography-Expert-purple?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Database-SQLite3-lightgrey?style=for-the-badge&logo=sqlite" />
</p>

<p align="center">
  <b>A full-stack legal case management system with AI-powered judgement analysis using Google Gemini, multi-role authentication, and steganography-based evidence verification.</b>
</p>

---

## 🖼️ Screenshots

### 🏠 Home Page
![Home](screenshots/home.png)

### 👮 Police Dashboard
![Police Dashboard](screenshots/police_dashboard.png)

### 📋 All Cases
![All Cases](screenshots/all_case.png)

### ✅ Completed Cases
![Completed Cases](screenshots/complet_case.png)

### 📜 Case History
![Case History](screenshots/case_history.png)

### ⚖️ Jury Dashboard
![Jury Dashboard](screenshots/jury_dashboard.png)

### 🔐 Login
![Login](screenshots/login.png)

---

## 🚀 Features

- 🔐 **Multi-role Login** — Citizen, Police, Lawyer, StegoExpert, and Jury (Admin)
- 👮 **Police** — Register, create cases, upload evidence files
- ⚖️ **Lawyer** — Edit cases, add evidence, trigger AI legal analysis via Gemini
- 🧪 **StegoExpert** — Approve/reject cases, edit case details, verify evidence
- 👨‍⚖️ **Jury** — Final AI-powered judgement generation for approved cases
- 👤 **Citizen** — View approved and completed cases with AI results
- 🤖 **AI Legal Analysis** — Google Gemini generates IPC sections, legal opinion, evidence needed
- 📄 **Final Judgement** — Jury triggers AI to produce final verdict with guilty/innocent decision
- 🗂️ **Case History** — Full case lifecycle tracking with status updates
- 📁 **Dual Evidence Support** — Upload two evidence files per case

---

## ⚙️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 4.x (Python) |
| Frontend | Bootstrap 5, HTML, CSS, JS |
| Database | SQLite3 |
| AI / LLM | Google Gemini 2.5 Flash API |
| Authentication | Django Auth + Session-based Jury Login |
| File Handling | Django Media Files |

---

## 🤖 AI Flow

```
LAWYER CASE ANALYSIS:
Lawyer fills case form
    → Django sends case details to Gemini 2.5 Flash
    → Gemini returns Explanation, IPC Sections, Legal Opinion, Evidence Needed
    → AI result saved to Case DB
    → Result displayed on case_result.html

JURY FINAL JUDGEMENT:
Jury selects an Approved case
    → Django sends full case data to Gemini 2.5 Flash
    → Gemini returns full judgement including Final Decision (guilty/not guilty)
    → AI result saved to Case DB
    → Result displayed on jury_ai_result.html
```

---

## 👥 Roles & Access

| Role | Registration | Access |
|------|-------------|--------|
| Citizen | Register via form | View completed/approved cases |
| Police | Register via form | Create cases, upload evidence |
| Lawyer | Register via form | Edit cases, trigger AI analysis |
| StegoExpert | Register via form | Approve/reject cases, edit all cases |
| Jury | `Superadmin@gmail.com` / `Superadmin@123` | Final AI judgement, all case access |

---

## 🛠️ Local Setup

### 1. Clone the repo
```bash
git clone https://github.com/ujjwalkatare/justice-system.git
cd justice-system
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your Gemini API Key

Open `justice_system/settings.py` and add:
```python
GEMINI_API_KEY = "your-gemini-api-key-here"
```

> Get your free API key from [Google AI Studio](https://aistudio.google.com/app/apikey)

### 5. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Run the server
```bash
python manage.py runserver
```

### 7. Open in browser
```
http://127.0.0.1:8000
```

---

## 📁 Project Structure

```
justice_system/
├── app/
│   ├── models.py          # Citizen, Police, Lawyer, StegoExpert, Case models
│   ├── views.py           # All role views + Gemini AI integration
│   ├── urls.py            # URL routing
│   └── admin.py           # Django admin registration
├── templates/
│   ├── index.html                    # Home page
│   ├── login.html                    # Unified login
│   ├── citizen_dashboard.html        # Citizen view
│   ├── police_dashboard.html         # Police dashboard
│   ├── created_cases.html            # Police case creation
│   ├── lawyer_case_form.html         # Lawyer AI case analysis form
│   ├── case_result.html              # AI result display
│   ├── stegoexpert_dashboard.html    # StegoExpert dashboard
│   ├── stegoexpert_all_cases.html    # Approve/reject cases
│   ├── jury_dashboard.html           # Jury dashboard
│   ├── jury_ai_result.html           # Final AI judgement display
│   └── ...
├── screenshots/           # UI screenshots
├── static/                # CSS, JS, images
├── manage.py
└── requirements.txt
```

---

## 📦 Requirements

```
django
google-generativeai
```

Install all:
```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Notes

- Gemini API key must be set in `settings.py` before running AI features
- Jury login uses hardcoded session-based auth (not a Django user account)
- Evidence files are stored in the `media/` folder (excluded from git)
- `db.sqlite3` is excluded from git — run migrations fresh after cloning

---

## 👨‍💻 Author

**Ujjwal Katare**

[![GitHub](https://img.shields.io/badge/GitHub-ujjwalkatare-black?style=flat&logo=github)](https://github.com/ujjwalkatare)

---

## ⭐ Give a Star

If you found this project helpful, please consider giving it a ⭐ on GitHub!
