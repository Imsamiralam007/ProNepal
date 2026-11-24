# School Programming Learning & Assessment Platform

> A web-based programming learning and assessment platform for Technical Computer Engineering students (Grades 9–12).

## 1. Introduction

The School Programming Learning & Assessment Platform is a web application designed to make programming education more practical, accessible, and manageable for schools.

The platform will allow students to practice programming, complete assignments, submit source code, and receive evaluation results.

Teachers will be able to create programming assignments, manage classrooms, review submissions, and monitor student performance.

School administrators will manage students, teachers, and classrooms, while the Super Admin will manage the entire platform.

The project will initially target a single school but will be architected to support multiple schools in the future.

### 1.1 Main Goals

- Provide a centralized programming learning platform.
- Simplify assignment creation and distribution.
- Allow students to submit programming solutions online.
- Automatically evaluate programming submissions.
- Help teachers monitor student performance.
- Provide school administrators with student and teacher management tools.
- Support multiple schools in the future.
- Provide English and Nepali language support.

## 2. Target Users

The initial target audience includes:

- Students studying in Grades 9–12.
- Technical Computer Engineering students.
- Computer Science teachers.
- School administrators.
- Platform administrators.

### Initial Project Scope

| Requirement | Initial Decision |
|---|---|
| Target audience | Grades 9–12 |
| Initial school count | One |
| Future school support | Multiple |
| Initial programming language | Python |
| Future languages | C and C++ |
| Frontend | HTML, CSS, JavaScript |
| Styling | Tailwind CSS (optional) |
| Backend | Python + FastAPI |
| Database | SQL-based relational DBMS |
| Authentication | JWT |
| Authorization | Role-Based Access Control |
| Interface languages | English and Nepali |
| Initial pricing | Free |

## 3. Technology Stack

The project will use technologies that are relatively easy to learn, understand, and maintain.

### 3.1 Frontend

**HTML5**

Used to create the structure of web pages, forms, buttons, tables, and dashboards.

**CSS3**

Used to style the application and create responsive layouts.

**JavaScript**

Used for frontend functionality, API communication, form validation, and dynamic content.

Important JavaScript concepts required:

- Variables and data types
- Functions
- Arrays and objects
- DOM manipulation
- Event listeners
- Fetch API
- Promises
- Async/Await
- JSON
- Error handling

**Tailwind CSS**

An optional utility-first CSS framework to speed up styling.

**Monaco Editor**

A possible code editor for students to write programming solutions.

### 3.2 Backend

**Python**

The primary backend programming language.

**FastAPI**

A Python framework used to create REST APIs.

FastAPI will handle:

- API endpoints
- Request validation
- Authentication
- Authorization
- Business logic
- Database operations
- Error handling

**Pydantic**

Used to validate incoming data and define API request and response structures.

**JWT**

Used to authenticate users and protect private endpoints.

**Password Hashing**

Argon2 or another suitable password hashing algorithm will be used to store passwords securely.

### 3.3 Database

The project will use a relational database management system that supports SQL.

Since SQL knowledge is already available, the initial development will focus on SQL fundamentals instead of introducing a new database-specific technology.

Important SQL concepts:

- Database creation
- Table creation
- Primary keys
- Foreign keys
- Constraints
- INSERT
- SELECT
- UPDATE
- DELETE
- WHERE
- JOIN
- GROUP BY
- ORDER BY
- Aggregate functions
- Indexes
- Transactions

The initial implementation should avoid unnecessary database-specific features.

This will make it easier to adopt another SQL database system, such as PostgreSQL, in the future.

### 3.4 Development Tools

- Visual Studio Code
- Git
- GitHub
- FastAPI Swagger UI
- Browser Developer Tools
- SQL client or database management software

## 4. System Architecture

The application will follow a three-layer architecture.

1. Frontend
2. Backend
3. Database

### 4.1 How the Application Works

The basic communication flow is:

```text
             USER
               |
               v
       FRONTEND APPLICATION
       HTML + CSS + JavaScript
               |
               | HTTP Request
               v
         FASTAPI BACKEND
               |
               v
       REQUEST VALIDATION
               |
               v
        BUSINESS LOGIC
               |
               v
        SQL DATABASE
               |
               v
        HTTP RESPONSE
               |
               v
          FRONTEND
               |
               v
       RESULT TO USER
```

### 4.2 Example: Student Registration

Suppose a school administrator wants to register a new student.

The process will be:

1. The administrator opens the student registration page.
2. The administrator enters the student's information.
3. The frontend collects the form data.
4. JavaScript sends a POST request to FastAPI.
5. FastAPI receives the request.
6. Pydantic validates the submitted information.
7. The backend checks for duplicate accounts.
8. The backend verifies the administrator's permissions.
9. The password is securely hashed.
10. The student information is inserted into the SQL database.
11. FastAPI returns a JSON response.
12. JavaScript displays the registration result.

**Important:** The frontend will never connect directly to the SQL database. All database operations must happen through the backend.

## 5. User Roles and Permissions

The platform will have four main user roles.

### 5.1 Super Admin

The Super Admin controls the entire platform.

Responsibilities:

- Create new schools.
- View all registered schools.
- Create and manage School Admin accounts.
- Activate or deactivate schools.
- Monitor platform activity.
- View platform-wide statistics.
- Manage platform-level announcements.

The Super Admin will have platform-level access.

### 5.2 School Admin

The School Admin manages an individual school.

Responsibilities:

- Manage school information.
- Register teachers.
- Register students.
- Create and manage classrooms.
- Assign teachers to classrooms.
- Enroll students into classrooms.
- View school-level statistics.
- Monitor school activity.

A School Admin must only be able to access information belonging to their own school.

### 5.3 Teacher

Teachers manage academic activities within their assigned classrooms.

Responsibilities:

- View assigned classrooms.
- View enrolled students.
- Create programming assignments.
- Write assignment descriptions.
- Set assignment deadlines.
- Create programming test cases.
- Review student submissions.
- View evaluation results.
- Monitor student performance.

Teachers should only access their authorized classrooms.

### 5.4 Student

Students use the platform to learn and practice programming.

Responsibilities:

- Log in to their accounts.
- View assigned classrooms.
- View programming assignments.
- Read assignment instructions.
- Write Python programs.
- Submit programming solutions.
- View submission history.
- View evaluation results.
- Track personal progress.

Students must not be able to access other students' private information or submissions.

## 6. Database Design

The platform will use a relational database structure.

Each major entity will have its own table.

### 6.1 Database Tables Overview

| Table | Purpose |
|---|---|
| users | Stores user accounts and login information |
| schools | Stores school information |
| classrooms | Stores classroom details |
| enrollments | Connects students with classrooms |
| teacher_classrooms | Connects teachers with classrooms |
| subjects | Stores academic subjects |
| topics | Stores subject topics |
| questions | Stores programming questions |
| assignments | Stores teacher-created assignments |
| test_cases | Stores programming test cases |
| submissions | Stores student code submissions |
| evaluation_results | Stores evaluation outcomes |
| announcements | Stores announcements |
| audit_logs | Stores important system activities |

### 6.2 Users Table

Stores information about all four user roles.

Suggested columns:

| Column | Description |
|---|---|
| id | Unique user identifier |
| full_name | User's full name |
| email | Login email |
| password_hash | Hashed password |
| role | User role |
| school_id | Associated school |
| is_active | Account status |
| created_at | Account creation date |
| updated_at | Last update date |

The `role` column will distinguish between:

- super_admin
- school_admin
- teacher
- student

For platform-level Super Admin accounts, `school_id` can be NULL.

### 6.3 Schools Table

Stores registered school information.

Suggested columns:

- id
- school_name
- address
- contact_email
- contact_number
- is_active
- created_at

### 6.4 Classrooms Table

Stores classroom information.

Suggested columns:

- id
- school_id
- classroom_name
- grade
- academic_year
- created_at

Example:

A school might have:

- Grade 9 - Section A
- Grade 9 - Section B
- Grade 10 - Section A
- Grade 11 - Computer Engineering

### 6.5 Enrollments Table

Connects students with classrooms.

Suggested columns:

- id
- student_id
- classroom_id
- enrollment_date
- status

This table allows students to be enrolled in different classrooms over time.

### 6.6 Teacher Classrooms Table

Connects teachers with their assigned classrooms.

Suggested columns:

- id
- teacher_id
- classroom_id
- assigned_at

A teacher can manage multiple classrooms, and a classroom can have multiple teachers.

### 6.7 Subjects Table

Stores academic subjects.

Suggested columns:

- id
- subject_name
- description

Example:

Computer Engineering.

### 6.8 Topics Table

Stores topics within each subject.

Suggested columns:

- id
- subject_id
- topic_name
- description

Example topics:

- Introduction to Python
- Variables and Data Types
- Conditional Statements
- Loops
- Functions
- Lists and Tuples
- Dictionaries
- Object-Oriented Programming

### 6.9 Questions Table

Stores reusable programming questions.

Suggested columns:

- id
- topic_id
- title
- description
- difficulty
- created_by
- created_at

### 6.10 Assignments Table

Stores assignments created by teachers.

Suggested columns:

- id
- classroom_id
- teacher_id
- question_id
- title
- description
- programming_language
- deadline
- created_at

### 6.11 Test Cases Table

Stores test cases for automatic evaluation.

Suggested columns:

- id
- assignment_id
- input_data
- expected_output
- is_hidden
- created_at

### 6.12 Submissions Table

Stores student programming submissions.

Suggested columns:

- id
- assignment_id
- student_id
- source_code
- programming_language
- submission_status
- submitted_at

### 6.13 Evaluation Results Table

Stores programming evaluation results.

Suggested columns:

- id
- submission_id
- total_test_cases
- passed_test_cases
- failed_test_cases
- score
- execution_status
- evaluated_at

### 6.14 Announcements Table

Stores school and platform announcements.

Suggested columns:

- id
- school_id
- created_by
- title
- message
- created_at

### 6.15 Audit Logs Table

Records important administrative activities.

Suggested columns:

- id
- user_id
- action
- description
- created_at

## 7. Database Relationships

The following relationships will be used:

- One school can have multiple users.
- One school can have multiple classrooms.
- One classroom can have multiple students.
- One student can have multiple enrollments over time.
- One teacher can manage multiple classrooms.
- One classroom can have multiple teachers.
- One subject can contain multiple topics.
- One topic can contain multiple questions.
- One classroom can receive multiple assignments.
- One assignment can contain multiple test cases.
- One assignment can receive multiple submissions.
- One submission can have an evaluation result.

Primary keys and foreign keys will maintain relationships between tables.

Unique constraints should prevent duplicate accounts and duplicate enrollments.

## 8. Authentication and Authorization

Authentication and authorization are essential security components.

### 8.1 Authentication

Authentication answers:

**Who are you?**

The platform will use JWT-based authentication.

Login workflow:

1. User enters email and password.
2. Frontend sends credentials to the login API.
3. FastAPI retrieves the corresponding account.
4. Backend verifies the password hash.
5. Backend generates a signed JWT access token.
6. The client receives the authentication response.
7. Protected requests include the token.
8. FastAPI verifies the token before processing protected operations.

Passwords must never be stored in plain text.

### 8.2 Authorization

Authorization answers:

**What are you allowed to do?**

The platform will use Role-Based Access Control (RBAC).

Initial permission matrix:

| Action | Super Admin | School Admin | Teacher | Student |
|---|---|---|---|---|
| Create schools | Yes | No | No | No |
| Manage school admins | Yes | No | No | No |
| Manage teachers | Yes | Yes | No | No |
| Manage students | Yes | Yes | No | No |
| Manage classrooms | Yes | Yes | No | No |
| Create assignments | No | No | Yes | No |
| Submit assignments | No | No | No | Yes |
| View own results | No | No | No | Yes |
| View classroom results | Yes | Yes | Yes | No |
| Manage platform | Yes | No | No | No |

These are initial permissions. The backend must also verify school ownership, classroom assignments, and individual data access.

## 9. API Design

FastAPI will expose REST API endpoints.

### 9.1 Authentication APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/auth/login | Login |
| POST | /api/auth/logout | Logout |
| GET | /api/auth/me | Current user information |

### 9.2 School APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/schools | Create school |
| GET | /api/schools | List schools |
| GET | /api/schools/{school_id} | School details |
| PUT | /api/schools/{school_id} | Update school |
| DELETE | /api/schools/{school_id} | Delete/deactivate school |

### 9.3 Student APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/students | Register student |
| GET | /api/students | List students |
| GET | /api/students/{student_id} | Student details |
| PUT | /api/students/{student_id} | Update student |
| DELETE | /api/students/{student_id} | Deactivate student |

### 9.4 Teacher APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/teachers | Register teacher |
| GET | /api/teachers | List teachers |
| GET | /api/teachers/{teacher_id} | Teacher details |
| PUT | /api/teachers/{teacher_id} | Update teacher |

### 9.5 Classroom APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/classrooms | Create classroom |
| GET | /api/classrooms | List classrooms |
| GET | /api/classrooms/{classroom_id} | Classroom details |
| PUT | /api/classrooms/{classroom_id} | Update classroom |

### 9.6 Assignment APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/assignments | Create assignment |
| GET | /api/assignments | List assignments |
| GET | /api/assignments/{assignment_id} | Assignment details |
| PUT | /api/assignments/{assignment_id} | Update assignment |
| DELETE | /api/assignments/{assignment_id} | Delete assignment |

### 9.7 Submission APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/submissions | Submit code |
| GET | /api/submissions | List authorized submissions |
| GET | /api/submissions/{submission_id} | Submission details |

### 9.8 Evaluation APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/submissions/{submission_id}/evaluate | Evaluate submission |
| GET | /api/submissions/{submission_id}/result | View evaluation result |

All endpoints must validate permissions and resource ownership.

## 10. Student Registration Workflow

The first major feature to implement will be Student Registration.

### Step 1: Create HTML Form

Create a simple HTML form containing:

- Full name
- Email
- Password or initial credential setup
- Grade
- Classroom selection

### Step 2: Send POST Request

JavaScript will collect the form information and send a POST request to FastAPI.

Example:

```javascript
const response = await fetch("/api/students", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        full_name: "Samir Alam",
        email: "student@example.com"
    })
});

const result = await response.json();
console.log(result);
```

This is an illustrative API request. The final registration schema will also include the required credential and enrollment fields.

### Step 3: Receive Request in FastAPI

FastAPI receives the JSON request.

Example:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class StudentCreate(BaseModel):
    full_name: str
    email: str

@app.post("/api/students")
def create_student(student: StudentCreate):
    return {
        "message": "Student registration request received",
        "student": student
    }
```

The current implementation validates requests and stores student records in `student.json` as a local development store. SQL persistence, credential handling, and permission checks are not yet implemented.

### Step 4: Connect SQL Database

The next implementation will connect FastAPI with the database.

The backend will:

1. Validate the request.
2. Verify permissions.
3. Check duplicate records.
4. Hash the password.
5. Insert the student record.
6. Create the classroom enrollment.
7. Return the response.

### Step 5: Display the Result

JavaScript will receive the JSON response and show an appropriate success or error message.

This complete flow will establish the foundation for the entire application.

## 11. Programming Assignment and Evaluation System

The platform's main educational feature will be online programming assignments.

### 11.1 Teacher Creates an Assignment

A teacher will be able to:

- Enter assignment title.
- Write problem description.
- Select programming language.
- Define input and output requirements.
- Add test cases.
- Set submission deadline.
- Assign it to a classroom.

### 11.2 Student Submits Code

Students will:

1. Open the assignment.
2. Read the question.
3. Write code using an online editor.
4. Submit the solution.
5. Receive the submission status.
6. View evaluation results when available.

### 11.3 Automatic Code Evaluation

Example assignment:

**Question:** Write a Python program to add two numbers.

Input:

```text
5 10
```

Expected output:

```text
15
```

Student solution:

```python
a, b = map(int, input().split())
print(a + b)
```

Evaluation process:

1. Receive source code.
2. Verify student permissions.
3. Store the submission.
4. Send the code to an isolated execution environment.
5. Execute against test cases.
6. Compare actual and expected outputs.
7. Calculate the score.
8. Save evaluation results.
9. Display the result to authorized users.

**Security:** Never execute arbitrary student code directly inside the main FastAPI process. A separate sandbox with CPU, memory, time, and filesystem restrictions is required.

## 12. Frontend Pages

### Public Pages

- Home
- Login
- About Platform

### Super Admin Dashboard

- Dashboard
- School Management
- School Admin Management
- Platform Statistics

### School Admin Dashboard

- Dashboard
- Student Management
- Teacher Management
- Classroom Management
- Enrollment Management

### Teacher Dashboard

- Dashboard
- My Classrooms
- Student List
- Create Assignment
- Assignment Management
- Student Submissions
- Evaluation Results

### Student Dashboard

- Dashboard
- My Classrooms
- My Assignments
- Code Editor
- Submission History
- My Results
- Progress Tracking

## 13. Project Folder Structure

```text
school-programming-platform/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── permissions.py
│   │   │
│   │   ├── database/
│   │   │   ├── connection.py
│   │   │   └── base.py
│   │   │
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routers/
│   │   ├── services/
│   │   └── dependencies/
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── index.html
│   ├── login.html
│   │
│   ├── admin/
│   ├── teacher/
│   ├── student/
│   │
│   ├── css/
│   ├── js/
│   └── assets/
│
├── database/
│   ├── schema.sql
│   └── seed.sql
│
├── docs/
│   ├── architecture.md
│   ├── database-design.md
│   └── api-documentation.md
│
├── .gitignore
└── README.md
```

The structure is a proposed starting point and can be modified as the application grows.

## 14. Development Roadmap

Development will be divided into small phases.

### Phase 1: Project Setup

- Create project directory.
- Set up Python virtual environment.
- Install FastAPI.
- Create the main application.
- Understand HTTP methods.
- Understand API endpoints.
- Build a basic HTML form.
- Connect the form to FastAPI.

### Phase 2: SQL Database Integration

- Understand relational database concepts.
- Create the database.
- Create the users table.
- Create the schools table.
- Implement INSERT queries.
- Implement SELECT queries.
- Implement UPDATE queries.
- Implement DELETE queries.
- Connect FastAPI with SQL.

### Phase 3: Student CRUD

- Create student registration form.
- Implement student creation.
- Implement student listing.
- Implement student details.
- Implement student updating.
- Implement student deletion.
- Test all operations.

### Phase 4: Authentication

- Implement login.
- Implement password hashing.
- Implement JWT authentication.
- Protect private endpoints.
- Implement role-based authorization.

### Phase 5: School Management

- Create school management APIs.
- Implement teacher management.
- Implement classroom management.
- Implement student enrollment.
- Implement school-level data isolation.

### Phase 6: Assignment Management

- Implement subjects and topics.
- Implement question management.
- Implement assignment creation.
- Implement assignment listing.
- Implement deadlines.
- Implement test cases.

### Phase 7: Submission and Evaluation

- Implement code editor.
- Implement code submission.
- Store source code.
- Build isolated Python execution.
- Implement automatic evaluation.
- Store evaluation results.

### Phase 8: Dashboards

- Super Admin dashboard.
- School Admin dashboard.
- Teacher dashboard.
- Student dashboard.
- Progress tracking.
- Announcements.

### Phase 9: Testing and Deployment

- Test all APIs.
- Test authentication.
- Test permissions.
- Test database relationships.
- Test school data isolation.
- Test code execution security.
- Deploy the application.

## 15. Security Requirements

Security must be included from the beginning.

- Never store plain-text passwords.
- Never trust frontend role information.
- Validate every request.
- Enforce authorization on the backend.
- Restrict users to their authorized school and classroom data.
- Use parameterized SQL queries or safe database libraries.
- Keep secret keys in environment variables.
- Protect student information.
- Isolate submitted code execution.
- Apply execution time and memory limits.
- Maintain audit logs for important actions.

## 16. Features Outside the Initial MVP

The following features are planned for later versions:

- C programming support.
- C++ programming support.
- AI-powered tutoring.
- AI-based code evaluation.
- Mobile applications.
- Payment gateway integration.
- Certificate generation.
- Online proctoring.
- Advanced analytics.
- Multi-school onboarding.

## 17. Future Improvements

The architecture should support future development without requiring a complete rewrite.

Potential improvements:

- Migration to PostgreSQL.
- Multiple programming languages.
- More advanced evaluation systems.
- AI-powered programming assistance.
- Advanced student analytics.
- Additional language support.
- More sophisticated teacher dashboards.
- Multiple-school management.

## 18. Learning and Development Principles

This project will also serve as a practical learning experience.

Development principles:

1. Build one feature at a time.
2. Understand every important line of code.
3. Learn the frontend-to-backend communication flow.
4. Understand how FastAPI interacts with SQL.
5. Learn database relationships through practical examples.
6. Test every API endpoint.
7. Avoid unnecessary frameworks.
8. Keep code readable and maintainable.
9. Separate routing, business logic, and database operations.
10. Prioritize working fundamentals over advanced features.

A beginner should be able to understand the project by reading this documentation and following the development roadmap.

## 19. Final Vision

The long-term goal is to develop a centralized programming education platform for schools offering Technical Computer Engineering.

Students should be able to learn programming through practical assignments, submit code, and receive immediate evaluation.

Teachers should be able to manage academic activities efficiently, while administrators should have complete control over their respective schools.

The initial version will focus on:

- One school.
- Four user roles.
- Python programming.
- Student and teacher management.
- Classroom management.
- Programming assignments.
- Code submissions.
- Automatic evaluation.

The architecture will remain flexible enough to support multiple schools, additional programming languages, and advanced educational features.

---

**Core Stack:** HTML, CSS, JavaScript, FastAPI, Python and SQL.

**Initial Programming Language:** Python.

**Database Approach:** SQL-based relational database, without mandatory PostgreSQL-specific dependencies.

**Development Philosophy:** Build simple, understand deeply, and scale gradually.
