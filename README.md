# readers-digest

# Readers Digest API

A Django REST Framework API for tracking books you have read, organizing them by category, and leaving reviews.

---

## Project Overview

Readers Digest allows authenticated users to:
- Add books they have read to the system
- Organize books into categories
- Write reviews with a numeric rating and comment for any book in the system

---

## Setup & Installation

### Prerequisites
- Python 3.x
- Pipenv

### Steps

1. Clone the repository and navigate into the project directory:
```bash
git clone <your-repo-url>
cd readers-digest
```

2. Install dependencies:
```bash
pipenv install
pipenv shell
```

3. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Seed the database:
```bash
sh seed_database.sh
```

5. Start the development server:
```bash
python manage.py runserver
```

---

## Data Models

- **User** — Django's built-in `auth_user` model handles authentication
- **Book** — Stores title, author, ISBN, cover image, and owner
- **Category** — Stores a category name
- **BookCategory** — Intersection table linking books to categories with a timestamp
- **Review** — Stores a rating (1-10), comment, and auto-generated date posted