Frontend Repo: https://github.com/NJP-10/DATASTALGO-quiz4.git

# Project Management System (ClickUp Clone)

A Django REST Framework-based project management system that allows administrators, managers, and users to manage projects and tasks with role-based access control.

## 📋 Project Overview

This application provides a comprehensive project and task management system with the following key features:
- **User Management**: Custom user model with role-based access (Admin, Manager, User)
- **Project Management**: Create and track projects with status monitoring and time tracking
- **Task Management**: Assign tasks to users with automatic hours calculation
- **Role-Based Permissions**: Different access levels for Admin, Manager, and User roles
- **Automatic Time Tracking**: Signals-based automatic calculation of hours consumed

---

## 🚀 Current Implementation Status

### ✅ Completed Features

- [x] **Models Implementation**
  - [x] CustomUserModel (Users app)
  - [x] Project Model (Projects app)
  - [x] Task Model (Tasks app)
  
- [x] **Serializers Implementation**
  - [x] User Serializers
  - [x] Project Serializers
  - [x] Task Serializers
  
- [x] **Permissions Implementation**
  - [x] Role-based permission classes
  - [x] Admin-only permissions
  - [x] Manager permissions
  - [x] User permissions

### ⏳ Pending Features

- [ ] **Views Implementation**
  - [ ] ProjectListView (with role-based filtering)
  - [ ] ProjectDetailView (with role-based access)
  - [ ] ProjectCreateView (Admin only)
  - [ ] TaskCreateView (Admin & Manager)
  - [ ] UserCreateView (Admin only)
  
- [ ] **Signals Implementation**
  - [ ] Task hours_consumed auto-calculation signal
  - [ ] Project hours_consumed aggregation signal
  
- [ ] **Authentication**
  - [ ] SimpleJWT implementation
  - [ ] Token authentication endpoints

---

## 📊 Data Models

### 1. CustomUserModel
Located in: `users/models.py`

| Field | Type | Description |
|-------|------|-------------|
| `first_name` | CharField | User's first name |
| `last_name` | CharField | User's last name |
| `username` | CharField | Unique username |
| `email` | EmailField | User's email address |
| `role` | CharField | User role (ADMIN/MANAGER/USER) |

**Roles:**
- `ADMIN`: Full access to all features
- `MANAGER`: Can create tasks and view assigned projects
- `USER`: Can view assigned tasks and related projects

---

### 2. Project Model
Located in: `project/models.py`

| Field | Type | Description |
|-------|------|-------------|
| `project_name` | CharField | Name of the project |
| `project_description` | TextField | Detailed project description |
| `status` | CharField | Project status (CREATED/IN PROGRESS/OVERDUE/COMPLETED) |
| `hours_consumed` | DecimalField | Total hours consumed (auto-calculated) |
| `start_date` | DateField | Project start date |
| `end_date` | DateField | Project end date |

**Status Values:**
- `CREATED`: Project created but not started
- `IN PROGRESS`: Project currently active
- `OVERDUE`: Project past end date
- `COMPLETED`: Project finished

---

### 3. Task Model
Located in: `tasks/models.py`

| Field | Type | Description |
|-------|------|-------------|
| `project` | ForeignKey | Related project |
| `task_name` | CharField | Name of the task |
| `task_description` | TextField | Detailed task description |
| `status` | CharField | Task status (CREATED/IN PROGRESS/OVERDUE/COMPLETED) |
| `hours_consumed` | DecimalField | Hours consumed (auto-calculated) |
| `user_assigned` | ForeignKey | Assigned user |
| `start_date` | DateField | Task start date |
| `end_date` | DateField | Task end date |

---

## 🔐 API Endpoints (Planned)

### Authentication
