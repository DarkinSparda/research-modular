# Modular Architecture - Task Board Application

A modular implementation of a task management application with a Django backend and React frontend. This project demonstrates best practices for organizing code into separate, reusable services and modules.

## Architecture Overview

### Backend Structure
The backend is organized into independent apps, each with its own:
- **models.py** - Database models
- **api.py** - API endpoints  
- **services.py** - Business logic and reusable functions
- **permissions.py** - Permission/authorization helpers
- **schemas.py** - Request/response validation schemas
- **migrations/** - Database migrations

### Apps
- **users** - User registration, authentication, JWT token management
- **boards** - Board creation, management, and member management
- **tasks** - Task CRUD operations, lists, and assignments

### Frontend
React application built with:
- Redux for state management
- TypeScript for type safety
- Tailwind CSS for styling
- Axios for API communication with JWT authentication

## Getting Started

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user (returns JWT)
- `GET /api/auth/me` - Get current authenticated user

### Boards
- `GET /api/boards/` - List all user's boards
- `POST /api/boards/` - Create new board
- `GET /api/boards/{id}` - Get board details
- `PUT /api/boards/{id}` - Update board
- `DELETE /api/boards/{id}` - Delete board
- `POST /api/boards/{id}/members/` - Add member to board
- `DELETE /api/boards/{id}/members/{member_id}` - Remove member

### Tasks
- `POST /api/boards/{id}/tasks/` - Create task
- `PUT /api/tasks/{id}` - Update task
- `DELETE /api/tasks/{id}` - Delete task
- `POST /api/tasks/{id}/move` - Move task to different list

## Key Features

✅ User authentication with JWT tokens  
✅ Create and manage boards  
✅ Add members to boards  
✅ Organize tasks in lists  
✅ Drag & drop task management  
✅ Role-based access control  
✅ Permission-based API responses  

## Development

The modular architecture makes it easy to:
- Add new features without affecting existing code
- Reuse business logic across endpoints
- Test services independently
- Share permissions/validation logic

## Technologies

**Backend:**
- Django 4.x
- Django Ninja (REST API)
- Python-JOSE (JWT authentication)

**Frontend:**
- React 18
- Redux Toolkit
- TypeScript
- Tailwind CSS
- Axios

## License

MIT
