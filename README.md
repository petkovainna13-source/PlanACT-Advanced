# PlanACT 🎲

**Think it. Plan it. Do it.**

PlanACT is a Django web application for discovering activities, organizing free time, creating personal and shared plans, and connecting with others through reviews and discussions. Users can discover things to do based on budget, distance, environment, and personal preferences.

## Live Application

- [PlanACT — Live website](https://16.16.123.212/)
- [GitHub repository](https://github.com/petkovainna13-source/PlanACT-Advanced)

## Features

### Activity Discovery

- Browse activities with descriptions, locations, budgets, distances, images, and pet-friendly options.
- Create, edit, and delete personal activities.
- Filter activities by budget, distance, environment, and pet-friendliness.
- Sort activities by name, budget, or distance.
- Discover activities using the random activity picker.
- Organize activities into categories and assign multiple vibes.
- Upload custom activity images.

### Personal Planning

- Create, view, edit, and delete activity plans containing multiple activities.
- Schedule plans for specific dates and calculate their total estimated budget.
- Choose between public, shared, and private visibility.
- Explore public plans and save accessible plans created by other users.
- Manage personal, shared, and saved plans.

### User Accounts and Community

- Registration, login, and logout.
- Extended Django User model with profile picture, biography, and location.
- Profile editing with a disabled username field.
- Five-star activity ratings and owner-managed reviews.
- Average activity ratings and duplicate review prevention.
- Activity and plan discussions with author-controlled message deletion.
- Authentication, ownership, and visibility-based access restrictions.

### Additional Features

- Category and vibe management with permission-based access.
- Model and form validation, friendly errors, and deletion confirmations.
- Reusable form mixins, template inheritance, partial templates, and custom template tags and filters.
- Custom 404 and 500 error pages and responsive CSS design.
- REST API endpoints and asynchronous review email notifications.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Django 5.2.18 | Web framework |
| Django REST Framework 3.18.3 | REST API |
| SQLite | Default local database |
| PostgreSQL | Production database |
| Celery | Background task processing |
| Redis | Message broker and result backend |
| HTML and CSS | Frontend |
| Pillow | Image upload support |
| Model Bakery | Automated test data generation |
| python-dotenv | Environment configuration |
| dj-database-url | Database configuration |
| Gunicorn | Production WSGI server |
| Nginx | Reverse proxy and static/media serving |
| AWS EC2 | Cloud hosting |
| Let's Encrypt | HTTPS certificate |

Developed locally with Python 3.11 and deployed on Ubuntu with Python 3.12. Exact Python package versions are listed in `requirements.txt`.

## Project Structure

PlanACT contains eight Django applications:

| Application | Responsibility |
|---|---|
| `accounts` | Authentication and user profiles |
| `activities` | Activity CRUD, discovery, filtering, and sorting |
| `categories` | Category management |
| `vibes` | Vibe management |
| `planner` | Random activity selection and personal planning |
| `reviews` | Ratings, reviews, and background notifications |
| `discussions` | Activity and plan discussion messages |
| `api` | REST API serializers and views |

Other project components:

- `planact/` — Django settings, URL routing, and Celery configuration.
- `templates/` — Templates and reusable partials.
- `static/` — Stylesheets, default images, and static assets.
- `media/` — User-uploaded files, created or populated as needed.
- `requirements.txt` — Python dependencies.
- `.env.example` — Sample environment configuration.
- `manage.py` — Django management utility.

## Database Design

| Model | Description |
|---|---|
| User | Extended Django user account |
| Activity | Activity details, owner, category, and vibes |
| Category | Activity classification |
| Vibe | Activity preferences |
| ActivityPlan | Personal, shared, or public collection of activities |
| Review | User rating and review of an activity |
| Message | Discussion message associated with an activity or plan |

### One-to-Many Relationships

- Category → Activities
- User → Activities, Activity Plans, Reviews, and Messages
- Activity → Reviews and Messages
- Activity Plan → Messages

### Many-to-Many Relationships

- Activity ↔ Vibe
- ActivityPlan ↔ Activity
- ActivityPlan ↔ User (`shared_with`)
- ActivityPlan ↔ User (`saved_by`)

### Data Integrity

Model validators, form validation, and database constraints support non-negative budgets and distances, valid rating ranges, unique activity names, duplicate review prevention, and messages associated with exactly one activity or plan. Categories referenced by activities are protected from deletion. Plan forms reject past dates and require recipients for shared plans.

## Installation and Local Setup

The default local configuration uses SQLite and does not require PostgreSQL, Redis, a running Celery worker, or external credentials.

### 1. Clone the repository

```bash
git clone https://github.com/petkovainna13-source/PlanACT-Advanced.git
cd PlanACT-Advanced
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure the environment (optional)

The default development configuration works without a `.env` file. To customize it, copy `.env.example` to `.env`.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

To generate a unique secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

### 7. Create an administrator account (for content and permission management)

```bash
python manage.py createsuperuser
```

Choose your own username, email address, and password. Access the [Django administration panel](http://127.0.0.1:8000/admin/).

## Environment Variables

| Variable | Default | Purpose |
|---|---|---|
| `SECRET_KEY` | Development-only fallback | Django cryptographic secret |
| `DEBUG` | `True` | Development mode |
| `ALLOWED_HOSTS` | `127.0.0.1,localhost` | Comma-separated allowed hosts |
| `DATABASE_URL` | Local SQLite database | Database connection URL |
| `CELERY_BROKER_URL` | `redis://127.0.0.1:6379/0` | Celery message broker |
| `CELERY_RESULT_BACKEND` | `redis://127.0.0.1:6379/0` | Celery result backend |
| `ENABLE_REVIEW_EMAIL` | `False` | Enable asynchronous review notifications |

### Sample `.env`

```dotenv
SECRET_KEY=replace-with-your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Optional PostgreSQL configuration; SQLite is used by default.
# DATABASE_URL=postgresql://username:password@localhost:5432/planact_db

CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/0

ENABLE_REVIEW_EMAIL=False
```

The development fallback secret must not be used in production. Production requires a unique secret key and `DEBUG=False`. Keep real credentials and the actual `.env` file outside version control.

## Getting Started

The application supports an empty database and does not require preloaded data to start.

1. Create a superuser and log in to the administration panel.
2. Create initial categories and vibes.
3. Register a regular user account and log in.
4. Create an activity and explore filtering, sorting, and random suggestions.
5. Create an activity plan and select its visibility.
6. Register a second account to explore reviews, discussions, and shared plans.

No predefined local credentials are required. Users and administrators create their own accounts.

## User Roles and Permissions

| Role | Access |
|---|---|
| Anonymous visitor | Browse activities, public plans, reviews, public discussions, and public API data |
| Authenticated user | Manage personal content, profile, accessible plans, reviews, and discussions |
| Activity Moderator | View, add, change, and delete activities, categories, and vibes |
| Community Moderator | View, add, change, and delete reviews and discussion messages |
| Administrator | Full administrative access |

Two moderator groups are configured in the deployed application's administration panel. For a fresh local database, create `Activity Moderators` and `Community Moderators` through Django admin and assign the corresponding view, add, change, and delete model permissions. Moderator accounts require staff access but do not require superuser privileges.

### Plan Visibility

- **Public:** Accessible to everyone.
- **Shared:** Accessible to the owner and selected recipients.
- **Private:** Accessible only to the owner through the ordinary application interface.

Saving a plan does not grant access if its visibility changes to exclude the user.

## REST API

The application provides two read-only endpoints using Django REST Framework serializers and API views.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/activities/<activity_id>/messages/` | Retrieve activity discussion messages |
| GET | `/api/plans/<plan_id>/messages/` | Retrieve discussion messages for an accessible plan |

Serialized message data includes the message ID, author username, text, and creation timestamp.

Activity messages are publicly accessible. Plan messages respect plan visibility and ownership. Unauthorized access to restricted plans returns HTTP 404.

## Asynchronous Task Processing

Celery and Redis are used to process review email notifications in the background. When a new review is successfully submitted and notifications are enabled, the task is scheduled after the database transaction commits. The task can notify the activity owner when an email address is available.

### Running Celery Locally (Optional)

Start Redis, for example using Docker:

```bash
docker run -d --name planact-redis -p 127.0.0.1:6379:6379 redis:7-alpine
```

If the container already exists, use `docker start planact-redis` instead.

Set the following variable in `.env`:

```dotenv
ENABLE_REVIEW_EMAIL=True
```

Start Django in one terminal and the Celery worker in another, with the virtual environment activated in both.

```bash
python manage.py runserver
```

Windows worker:

```bash
celery -A planact worker --loglevel=info --pool=solo
```

Linux/macOS worker:

```bash
celery -A planact worker --loglevel=info
```

**Email backend:** The application uses Django's console email backend. Notification content is written to the worker output rather than delivered to an external inbox. No external email service credentials are required.

Keep `ENABLE_REVIEW_EMAIL=False` when Redis and Celery are not running.

## Automated Testing

The project includes 15 automated tests using Django's testing framework, Django REST Framework's APITestCase, and Model Bakery.

| Application | Tests |
|---|---:|
| Accounts | 3 |
| Activities | 4 |
| Planner | 3 |
| Reviews | 2 |
| Discussions | 1 |
| REST API | 2 |
| **Total** | **15** |

Tests cover registration, anonymous profile access restrictions, disabled username fields, public activity access, authenticated activity creation, owner editing, unauthorized deletion, public and private plan access, past-date validation, invalid ratings, duplicate reviews, unauthorized message deletion, and public and private discussion API access.

Run the complete suite with notifications disabled:

```bash
python manage.py test --verbosity=2
```

All 15 tests passed during local testing:

```text
Ran 15 tests in 1.710s

OK
```

Django automatically creates and destroys a separate test database.

## Security and Code Architecture

Security measures include Django ORM queries, template autoescaping, CSRF middleware, password hashing and validation, authentication-required views, ownership-restricted querysets, visibility-aware API access, form validation, database constraints, distinct moderator permissions, and environment-based configuration.

Production uses HTTPS redirection, secure cookies, HSTS, and locally bound database and Redis services.

The project uses class-based views, reusable base forms and mixins, separate application responsibilities, model properties, and template inheritance to promote maintainability and reuse.

## Static and Media Files

Static assets include stylesheets and default images. Media files include user-uploaded activity images and profile pictures.

- Static source directory: `static/`
- Collected static directory: `staticfiles/`
- Media directory: `media/`

Django handles development static/media serving, while Nginx serves these files directly in production.

Collect static assets with:

```bash
python manage.py collectstatic --noinput
```

## Production Deployment

PlanACT is hosted on an AWS EC2 instance running Ubuntu, with PostgreSQL, Gunicorn, Nginx, Redis, and Celery.

### Architecture

```text
Browser → HTTPS → Nginx → Gunicorn → Django → PostgreSQL
                    │                  │
                    └─ Static/Media    └─ Redis → Celery Worker
```

Gunicorn and Celery run as systemd services. HTTPS is configured using Let's Encrypt with automatic certificate renewal.

### Deployment Overview

1. Provision an AWS EC2 Ubuntu instance with restricted SSH access and public HTTP/HTTPS access.
2. Install Python, Git, PostgreSQL, Nginx, and Redis.
3. Create a PostgreSQL database and dedicated database user.
4. Clone the repository, create a virtual environment, and install dependencies.
5. Configure the production `.env` file.
6. Apply migrations and collect static files.
7. Configure Gunicorn and Celery systemd services.
8. Configure Nginx to proxy requests to Gunicorn and serve static/media files.
9. Configure HTTPS and automatic certificate renewal.
10. Create the administrator account and moderator groups.

### Sample Production Environment

```dotenv
SECRET_KEY=your-unique-production-secret
DEBUG=False
ALLOWED_HOSTS=your-production-host
DATABASE_URL=postgresql://username:password@127.0.0.1:5432/planact_db
CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/0
ENABLE_REVIEW_EMAIL=True
```

Replace placeholders with actual production values. URL-encode special characters in database credentials when necessary. Do not commit production secrets.

### Updating the Deployed Application

Connect to the server through SSH and run:

```bash
cd ~/PlanACT-Advanced
source .venv/bin/activate
git pull origin main
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart gunicorn
sudo systemctl restart celery
python manage.py check --deploy
```

Production database records and uploaded media are stored on the server independently of the GitHub repository.

## About the Project

PlanACT was originally developed as an individual project for the **SoftUni Django Basics Regular Exam — October 2026**.

It was subsequently extended for the **SoftUni Django Advanced Regular Exam — December 2026**, introducing authentication, profiles, personal planning, sharing, reviews, discussions, REST APIs, asynchronous processing, automated tests, and cloud deployment.

**Think it. Plan it. Do it.** 🎲
