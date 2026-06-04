# 📋 Nursing Job Tracker 

A personal dashboard to track nursing job applications – built with **Streamlit** and **pandas**.  
Easily add, edit, delete, and filter job applications. Designed to help nurses (or any job seeker) stay organised during the job search.

🔗 **Live demo (blank for privacy)** – [https://job-tracker-3b9n3rf5qntzdory4ktr3w.streamlit.app](https://job-tracker-3b9n3rf5qntzdory4ktr3w.streamlit.app)

> ⚠️ *The live demo starts empty because your personal application data stays on your own computer. See “Privacy & Data” below.*

---

## ✨ Features

- ➕ Add new applications (company, job title, requisition number, status, notes, resume version)
- ✏️ Edit / delete rows directly in the table (`st.data_editor`)
- 📊 Visualise status breakdown with a bar chart
- 🔍 Filter by status or company
- 💾 Persistent storage using a local CSV file (private to your machine)
- 📱 Responsive layout – works on desktop and mobile browsers

---

## 🧰 Tech stack (repos / libraries used)

| Tool | Purpose | Repo / Docs |
|------|---------|--------------|
| **Python** | Core language | [python.org](https://python.org) |
| **Streamlit** | Web app framework | [streamlit.io](https://streamlit.io) / [GitHub](https://github.com/streamlit/streamlit) |
| **pandas** | Data manipulation & CSV handling | [pandas.pydata.org](https://pandas.pydata.org) / [GitHub](https://github.com/pandas-dev/pandas) |
| **uv** | Fast Python package & env manager | [github.com/astral-sh/uv](https://github.com/astral-sh/uv) |
| **Git** | Version control | [git-scm.com](https://git-scm.com) |

Optional for deployment:  
- **Streamlit Community Cloud** – free hosting from GitHub repo  
- **GitHub Actions** (not used here, but can be added for CI)

---

## 🚀 Run it locally (on your own computer)

### Prerequisites
- macOS (Apple Silicon or Intel), Windows, or Linux  
- Python 3.9+  
- `uv` package manager (recommended) or `pip`

### Step‑by‑step setup on macOS ARM 
You will be working off the Terminal application

1. **Clone the repository**
   git clone https://github.com/darebornsolja1/Job-Tracker
   cd Job-Tracker
   
2. **Create a virtual environment and install dependencies**
   uv venv
   source .venv/bin/activate   
   uv add streamlit pandas
   
3. **Run the App**
   streamlit run app.py


⭐️ If this project helped you, please give it a star on GitHub! =D
#v1
