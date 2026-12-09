# CareConnect – Community Volunteer & Elderly Assistance Platform

A little help. A stronger community.

CareConnect is a web application designed to connect elderly residents with community volunteers for everyday, non-emergency assistance.

## Project Overview

This repository extends the original CareConnect project with backend and containerization components.

### My Implementation – Backend & DevOps

The following components have been added:

- **FastAPI:** Backend REST API.
- **MySQL:** Relational database integration.
- **SQLAlchemy:** Database connectivity and model management.
- **Docker:** Containerization of frontend and backend.
- **Docker Compose:** Multi-service application configuration.
- **Environment Configuration:** Database credentials and JWT secret managed through environment variables.

### Application Architecture

- Frontend: React, TypeScript and Vite.
- Backend: Python and FastAPI.
- Database: MySQL 8.0.
- Containerization: Docker.
- Orchestration: Docker Compose.

### Project Structure

```text
CareConnect/
├── Backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── database.py
│   │   └── main.py
│   ├── Dockerfile
│   └── requirements.txt
├── Database/
│   ├── schema.sql
│   └── seed.sql
├── Frontend/
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

### Docker Build

Build the application images:

```bash
docker compose build
```

The frontend and backend Docker images have been successfully built and the Docker Compose configuration validated.

**Note:** A fresh end-to-end deployment of the cloned repository is not yet verified.

### Environment Variables

Create a local `.env` file containing the required configuration:

```env
DB_NAME=careconnect_db
DB_USER=your_database_user
DB_PASSWORD=your_database_password
JWT_SECRET=your_secret_key
```

Never commit `.env` or publish actual credentials.

### Backend Health Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | API status |
| `/health` | Backend health check |
| `/db-health` | Database connectivity check |

## Original Project Attribution

This repository is a fork of the original CareConnect project by [saahil4643](https://github.com/saahil4643/CareConnect).

The original frontend application and project concept are retained, with additional backend, database and Docker-related implementation work in this repository.

### Prerequisites
- Node.js (v18+)
- npm (v9+)

### Installation & Running

From the root directory or inside `Frontend/`:

```bash
# Navigate into Frontend directory (if not already there)
cd Frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The application will be live at: **`http://localhost:5173/`**

*(Note: You can also run `npm run dev` directly from the root workspace directory).*

---

## 👥 Pre-Configured Demo Accounts

You can click any of the 1-Click buttons on the `/login` page or in the top **Demo Mode** banner:

| Role | Name | Email | Default Status |
| :--- | :--- | :--- | :--- |
| **Elderly Person** | Eleanor Vance | `eleanor@careconnect.demo` | Active senior resident |
| **Family Member** | David Vance | `david@careconnect.demo` | Son coordinating for Eleanor |
| **Volunteer** | Sarah Jenkins | `sarah@careconnect.demo` | 28 tasks completed, 4.9 rating |
| **Administrator** | Arthur Pendelton | `admin@careconnect.demo` | Coordinator oversight |

---

## 💾 LocalStorage Demo State

All demo state is managed in the browser via `src/services/storageService.ts` using the following LocalStorage keys:
- `careconnect_users_v1`: List of senior members, volunteers, family, and admin.
- `careconnect_current_user_v1`: Currently active authenticated session.
- `careconnect_requests_v1`: Assistance requests with chronological timelines and reviews.
- `careconnect_notifications_v1`: In-app notification records.
- `careconnect_text_size`: Accessibility font size mode (`normal` or `large`).

To wipe changes made during testing and restore fresh mock data, click the **Reset** button in the top demo banner or inside **Admin > System Settings**.

---

## 🔌 Django REST Framework Backend Integration Guide

CareConnect's frontend is architected with a decoupled service layer ready for direct backend integration. All operations in [`src/services/storageService.ts`](file:///d:/LOGIC/CareConnect/Frontend/src/services/storageService.ts) return typed Promises.

### Proposed Django REST Framework API Endpoints:

| Endpoint | Method | Frontend Service Equivalent |
| :--- | :--- | :--- |
| `/api/auth/login/` | `POST` | `login()` |
| `/api/auth/register/` | `POST` | `registerUser()` |
| `/api/users/me/` | `GET`, `PATCH` | `getCurrentUser()`, `updateUser()` |
| `/api/requests/` | `GET`, `POST` | `getAssistanceRequests()`, `createAssistanceRequest()` |
| `/api/requests/<id>/` | `GET`, `PATCH` | `getRequestById()`, `updateRequestStatus()` |
| `/api/requests/<id>/accept/` | `POST` | `acceptRequest()` |
| `/api/requests/<id>/assign/` | `POST` | `assignVolunteer()` |
| `/api/requests/<id>/feedback/` | `POST` | `submitFeedback()` |
| `/api/notifications/` | `GET`, `PATCH` | `getNotifications()`, `markNotificationRead()` |

To switch from LocalStorage to your live Django backend:
1. Replace `localStorage` reads/writes in [`src/services/storageService.ts`](file:///d:/LOGIC/CareConnect/Frontend/src/services/storageService.ts) with `fetch()` or `axios.create({ baseURL: 'http://localhost:8000/api' })`.
2. Attach the JWT token in `Authorization: Bearer <token>` headers.
3. UI components will not require any architectural changes because they consume the centralized [`useData()`](file:///d:/LOGIC/CareConnect/Frontend/src/context/DataContext.tsx) and [`useAuth()`](file:///d:/LOGIC/CareConnect/Frontend/src/context/AuthContext.tsx) hooks!

---

## ⚠️ Non-Emergency Disclaimer
CareConnect is intended solely for everyday, non-emergency assistance (groceries, medicine collection, companion appointments). It is **not** an emergency medical dispatch service. For urgent medical emergencies, users are instructed to dial **911** or local emergency authorities immediately.
