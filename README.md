# Vienna Career Navigator

Vienna Career Navigator is a full-stack career analytics platform developed to explore job opportunities, salary information, language requirements and in-demand skills in Vienna.

## Live Demo

https://vienna-career-navigator.onrender.com/

## API Documentation

https://vienna-career-navigator.onrender.com/docs

## Project Overview

The platform collects verified job listing data and presents it through a responsive web interface.

Users can:

- Explore current job listings
- Search by job title or company
- Filter by experience level
- Filter by remote, hybrid or on-site work type
- Filter by German language requirement
- View salary information
- Analyze in-demand technical skills
- Open original job application pages

## Technology Stack

### Frontend

- HTML5
- CSS3
- JavaScript

### Backend

- Python
- FastAPI
- Uvicorn
- Pydantic

### Database

- SQLite
- SQLAlchemy ORM

### Data Analysis

- Pandas
- Microsoft Excel
- Power BI

### Deployment

- GitHub
- Render

## Application Architecture

```text
Verified Job Listings
        ↓
CSV Data Source
        ↓
Python Import Script
        ↓
SQLite Database
        ↓
SQLAlchemy ORM
        ↓
FastAPI REST API
        ↓
HTML, CSS and JavaScript Frontend
        ↓
Live Render Deployment