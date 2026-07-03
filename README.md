# Dispatch — Django REST Task Manager

A simple full-stack Task Manager built to practice Django REST Framework (DRF)
concepts including ModelViewSets, Routers, and connecting a Django backend to
an independent JavaScript frontend via REST APIs.

## Features
- Full CRUD operations (Create, Read, Update, Delete) for tasks
- Priority levels (Low / Medium / High) with color-coded UI
- Mark tasks as complete
- Standalone HTML/CSS/JS frontend (no framework) consuming the Django API via `fetch()`
- CORS-enabled Django backend to allow cross-origin requests from the frontend

## Tech Stack
- **Backend:** Django, Django REST Framework, django-cors-headers
- **Frontend:** HTML, CSS, Vanilla JavaScript (fetch API)
- **Database:** SQLite (default)

## Project Structure
```
project/
├── tasks/
│   ├── models.py         # Task model
│   ├── serializers.py    # TaskSerializer
│   ├── views.py          # TaskViewSet (ModelViewSet)
│   └── urls.py            # Router-based URLs
├── project/
│   └── urls.py             # Main project URLs
└── frontend/
    └── index.html          # Standalone frontend client
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks/` | List all tasks |
| POST | `/api/tasks/` | Create a new task |
| GET | `/api/tasks/<id>/` | Retrieve a single task |
| PUT/PATCH | `/api/tasks/<id>/` | Update a task |
| DELETE | `/api/tasks/<id>/` | Delete a task |

## Setup & Run

### Backend
```bash
pip install django djangorestframework django-cors-headers
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

### Frontend
Open `frontend/index.html` using VS Code Live Server (or any local server),
then update the API base URL field if your backend runs on a different port.

## Learning Focus
This project was built to practice:
- Django REST Framework ViewSets and Routers vs. Generic Views vs. APIView
- Serializer validation
- Connecting a decoupled frontend to a Django REST backend
- Handling CORS in cross-origin API requests

## Push to GitHub
```bash
cd your-project-folder
git init
git add .
git commit -m "Initial commit: Django REST Task Manager"
git branch -M main
git remote add origin https://github.com/your-username/repo-name.git
git push -u origin main
```

---

## .gitignore

Copy the section below into a separate file named exactly `.gitignore` in your
project root (it must NOT be merged into this README — Git only reads a file
literally named `.gitignore`):

```
venv/
__pycache__/
*.pyc
db.sqlite3
.env
```
