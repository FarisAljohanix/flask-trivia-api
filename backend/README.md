# Backend - Trivia API

## Setup

### Requirements

- Python 3.12+
- PostgreSQL

### Install dependencies

From the `backend/` directory:

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

### Environment variables

The backend reads database configuration from environment variables.

```bash
export DB_NAME=trivia
export DB_USER="$USER"
export DB_PASSWORD=""
export DB_HOST=localhost
export DB_PORT=5432
```

You can also provide a full connection string instead:

```bash
export DATABASE_URL="postgresql://USER:PASSWORD@localhost:5432/trivia"
```

`DATABASE_URL` takes precedence over the individual `DB_*` variables.

## Database setup

Create and seed the development database from the `backend/` directory:

```bash
createdb trivia
psql trivia < trivia.psql
```

Create and seed the test database:

```bash
createdb trivia_test
psql trivia_test < trivia.psql
```

## Run the server

From the `backend/` directory:

```bash
source .venv/bin/activate
flask run
```

The API runs at `http://127.0.0.1:5000`.

## Run tests

From the `backend/` directory:

```bash
source .venv/bin/activate
python test_flaskr.py
```

## API reference

### `GET /categories`

- Returns all categories keyed by id.
- Request arguments: none
- Response:

```json
{
  "success": true,
  "categories": {
    "1": "Science",
    "2": "Art"
  }
}
```

### `GET /questions?page=<page>`

- Returns paginated questions, categories, and total question count.
- Request arguments:
  - `page` integer query parameter, default `1`
- Response:

```json
{
  "success": true,
  "questions": [
    {
      "id": 1,
      "question": "What is the capital of France?",
      "answer": "Paris",
      "category": 3,
      "difficulty": 1
    }
  ],
  "total_questions": 19,
  "current_category": null,
  "categories": {
    "1": "Science",
    "2": "Art"
  }
}
```

### `DELETE /questions/<question_id>`

- Deletes a single question by id.
- Request arguments:
  - `question_id` path parameter
- Response:

```json
{
  "success": true,
  "deleted": 12
}
```

### `POST /questions`

- Creates a new question when the payload contains `question`, `answer`, `category`, and `difficulty`.
- Searches questions when the payload contains `searchTerm`.

Create request body:

```json
{
  "question": "What color is the sky?",
  "answer": "Blue",
  "category": 1,
  "difficulty": 1
}
```

Create response:

```json
{
  "success": true,
  "created": 25
}
```

Search request body:

```json
{
  "searchTerm": "title"
}
```

Search response:

```json
{
  "success": true,
  "questions": [
    {
      "id": 5,
      "question": "What is the title of this seeded question?",
      "answer": "Seed answer",
      "category": 1,
      "difficulty": 1
    }
  ],
  "total_questions": 1,
  "current_category": null
}
```

### `GET /categories/<category_id>/questions`

- Returns all questions for the selected category.
- Request arguments:
  - `category_id` path parameter
- Response:

```json
{
  "success": true,
  "questions": [
    {
      "id": 3,
      "question": "Another science question",
      "answer": "Another answer",
      "category": 1,
      "difficulty": 2
    }
  ],
  "total_questions": 2,
  "current_category": "Science"
}
```

### `POST /quizzes`

- Returns one random question not present in `previous_questions`.
- If a category id other than `0` is provided, the question is limited to that category.
- Request body:

```json
{
  "previous_questions": [5, 9],
  "quiz_category": {
    "type": "Science",
    "id": 1
  }
}
```

- Response:

```json
{
  "success": true,
  "question": {
    "id": 14,
    "question": "What is electricity?",
    "answer": "Electricity is a form of energy.",
    "category": 1,
    "difficulty": 1
  }
}
```

If no questions remain, `question` is `null`.

## Error responses

Errors are returned as JSON in this format:

```json
{
  "success": false,
  "error": 404,
  "message": "resource not found"
}
```

Implemented error handlers:

- `400 bad request`
- `404 resource not found`
- `422 unprocessable`
- `500 internal server error`
