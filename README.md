# Job Tracker REST API

A backend REST API developed using Python, FastAPI,
PostgreSQL and SQLAlchemy to manage and track job
applications.

## Features

- User registration and login
- JWT-based authentication
- Secure password hashing using Argon2
- User-specific job application management
- CRUD operations
- Pagination, searching and filtering
- Ascending and descending sorting
- Job application status statistics
- Request data validation
- Exception handling
- Application logging
- Automated API testing using Pytest
- Code coverage using pytest-cov
- Interactive Swagger API documentation
- Docker containerization
- Docker Compose integration
- PostgreSQL data persistence using Docker volumes

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- Pydantic
- Psycopg
- Alembic
- PyJWT
- Argon2
- Uvicorn
- Pytest
- Docker
- Docker Compose
- Git and GitHub

## Project Architecture

Client / Swagger UI
        |
        v
FastAPI REST API
        |
        v
Authentication and Validation
        |
        v
API Routes and Business Logic
        |
        v
SQLAlchemy ORM
        |
        v
PostgreSQL Database

## Environment Configuration

The project provides two sample configuration files:

- .env.example
- .env.docker.example

Copy the appropriate example file and configure
your own database credentials and JWT secret key.

Actual environment files are excluded from Git
using .gitignore.

## Running with Docker Compose

1. Copy .env.docker.example to .env.docker.
2. Configure the environment variables.
3. Start the application:

```bash
docker compose --env-file .env.docker up -d --build
```

4. Check running containers:

```bash
docker compose --env-file .env.docker ps
```

5. Open Swagger UI:

http://localhost:8000/docs

## Docker Networking and Persistence

FastAPI and PostgreSQL run in separate containers.

The API communicates with PostgreSQL using the
Docker Compose service name 'db'.

A named Docker volume preserves PostgreSQL data
when containers are removed and recreated.

## Automated Testing

Configure a separate test database before
running automated tests.

```bash
python -m pytest
```

To measure code coverage:

```bash
python -m pytest --cov
```

## API Documentation

Swagger UI:
http://localhost:8000/docs

ReDoc:
http://localhost:8000/redoc

## Security

- JWT access token authentication
- Argon2 password hashing
- User-specific data access
- Environment-based secret management
- Request validation

## Running Locally

Create an empty PostgreSQL database and configure
the .env file using .env.example.

Initialize the fresh database:

```bash
python -c "from database import create_table; create_table()"
```

Record the migration revision after initializing
the database with the current models:

```bash
alembic stamp head
```

Start the FastAPI application:

```bash
uvicorn main:app --reload
```

Note: These initialization steps are intended for
a fresh database. They have been checked against
the existing development database, but fresh
database setup has not yet been tested separately.

## Author

Swetha Vemula

Python Backend Development Project