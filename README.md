# Trivia App

This repository contains my solution for the Udacity API Development and Documentation project.

Full-stack trivia application with a Flask API backend, PostgreSQL database, and React frontend.

## Project Structure

- `backend/` contains the Flask API, SQLAlchemy models, seed data, and tests.
- `frontend/` contains the React client.

## Prerequisites

Before you start, make sure you have:

- Python 3.12+
- PostgreSQL
- Node.js 16+ and npm

## Backend Setup

Open a terminal in the `backend/` directory:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

## Database Setup

Create the development database and load the seed data:

```bash
createdb trivia
psql trivia < trivia.psql
```

If your local PostgreSQL username, password, host, or port differs from the defaults, export the connection settings before running the server:

```bash
export DB_NAME=trivia
export DB_USER="$USER"
export DB_PASSWORD=""
export DB_HOST=localhost
export DB_PORT=5432
```

You can also provide a complete connection string instead:

```bash
export DATABASE_URL="postgresql://USER:PASSWORD@localhost:5432/trivia"
```

## Run The Backend

From the `backend/` directory with the virtual environment activated:

```bash
flask --app flaskr run
```

The API will be available at `http://127.0.0.1:5000`.

## Frontend Setup

Open a second terminal in the `frontend/` directory:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm start
```

The frontend will run at `http://localhost:3000` and will proxy API requests to the Flask backend.

## Run Tests

From the `backend/` directory with the virtual environment activated:

```bash
python test_flaskr.py
```

The test suite expects a PostgreSQL database named `trivia_test`. Create and seed it with:

```bash
createdb trivia_test
psql trivia_test < trivia.psql
```

## Main API Endpoints

- `GET /categories`
- `GET /questions?page=<page>`
- `DELETE /questions/<question_id>`
- `POST /questions`
- `GET /categories/<category_id>/questions`
- `POST /quizzes`

For the backend API response formats and endpoint details, see [backend/README.md](./backend/README.md).
