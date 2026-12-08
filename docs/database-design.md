
# Database Design

## Overview

Mimir uses PostgreSQL as its relational database
and SQLAlchemy for object-relational mapping.

The initial schema supports courses, academic years,
modules, students and discussion posts.

## Entity Relationship Diagram

```mermaid
erDiagram
    COURSES ||..o{ ACADEMIC_YEARS : contains
    ACADEMIC_YEARS ||..o{ MODULES : contains
    ACADEMIC_YEARS ||..o{ STUDENTS : includes
    STUDENTS ||..o{ POSTS : creates
    COURSES ||..o{ POSTS : contains
    MODULES |o..o{ POSTS : categorises

    COURSES {
        int id PK
        varchar code UK
        varchar name
    }

    ACADEMIC_YEARS {
        int id PK
        int course_id FK
        int year_number
    }

    MODULES {
        int id PK
        int academic_year_id FK
        varchar code
        varchar name
    }

    STUDENTS {
        int id PK
        int academic_year_id FK
        varchar display_name
        varchar email UK
    }

    POSTS {
        int id PK
        int student_id FK
        int course_id FK
        int module_id FK "Nullable"
        varchar title
        text content
        timestamptz created_at
    }
```

## Database Constraints

- Each table has a primary key.
- Foreign keys maintain referential integrity.
- Course codes must be unique.
- Student email addresses must be unique.
- Academic year numbers must be unique within a course.
- Module codes must be unique within an academic year.
- Required attributes must not be null.

## Design Decisions

The Shared Course Feed and module-specific feeds
retrieve records from the same posts table.

Posts may optionally belong to a module. Posts
without a module represent general course discussions.

The backend must validate that the author, course
and selected module are associated with the same course.

## Development Environment

PostgreSQL will run inside a Docker container
managed using Docker Compose.

A persistent Docker volume will retain database
records between container restarts.

Database credentials will be managed using
environment variables.

## Current Limitations

The initial prototype uses synthetic student profiles.

Authentication and authorisation will be implemented
in a later development stage. Until then, the prototype
will remain local and will not use real student data.

The schema will be extended to support comments,
helpful voting, moderation and AI-powered features.
