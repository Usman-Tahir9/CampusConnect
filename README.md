# CampusConnect

**A Campus Lost & Found Management Platform**

CampusConnect is a Django-based web application designed to help students report lost and found belongings, discover relevant reports, and reconnect lost items with their owners.

## Features

- Student registration and authentication
- Submit Lost and Found reports
- Upload images of reported items
- Browse and search reports
- Filter reports by type and category
- Edit your own reports
- Mark your own reports as resolved
- Reply to reports
- Suggest and confirm Lost and Found matches
- Django administration panel
- Responsive user interface

## Technology Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Database:** MySQL
- **Image Processing:** Pillow
- **Environment Configuration:** python-dotenv

## Project Structure

- `accounts/` – User authentication and account management
- `items/` – Lost and Found reports, replies and matching
- `claims/` – Claims application
- `dashboard/` – Homepage and dashboard functionality
- `config/` – Django project configuration
- `templates/` – HTML templates
- `static/` – CSS, JavaScript and visual assets

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Campus_Lost_Found
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and enter your own Django secret key and MySQL credentials.

### 5. Configure MySQL

Create a MySQL database named:

`campus_lost_found_db`

Make sure your database credentials match your `.env` configuration.

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Security

- Sensitive environment variables are excluded from version control.
- Database backups and uploaded media are excluded from the repository.
- Each developer should configure their own `.env` file.

## Project Status

Version 1 development and testing in progress.

## Author

Developed as a BSSE student.
