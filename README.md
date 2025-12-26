# Gym Backend - Django REST API

A Django REST API for a gym management system with user authentication and membership management.

## Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv venv
```

### 2. Activate Virtual Environment
- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
Copy the example environment file:
```bash
cp .env.example .env
```

Edit `.env` file with your actual database credentials and secret key.

### 5. Database Setup
- Ensure PostgreSQL is installed and running
- Create a database named `gym_db`
- Update database settings in `.env` file

### 6. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser
```bash
python manage.py createsuperuser
```

### 8. Run Development Server
```bash
python manage.py runserver
```

## API Endpoints

### Authentication
- `POST /api/users/login/` - User login
- `GET /api/users/profile/` - Get current user profile (authenticated)

### Users
- `GET /api/users/` - List all users (authenticated)
- `POST /api/users/` - Create new user
- `GET /api/users/{id}/` - Get user details
- `PUT /api/users/{id}/` - Update user
- `DELETE /api/users/{id}/` - Delete user

### Admin
- `/admin/` - Django admin interface

## Features

- Custom user model with gym-specific fields
- JWT authentication ready
- RESTful API design
- CORS support for frontend integration
- PostgreSQL database
- Media file handling for user uploads

## User Model Fields

- `email` (unique, used as username)
- `username`
- `first_name`, `last_name`
- `phone_number`
- `date_of_birth`
- `membership_start_date`
- `membership_end_date`
- `is_active_member`
- `created_at`, `updated_at`
