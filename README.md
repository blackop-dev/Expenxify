# Expenxify

A simple expense tracker built to manage daily expenses, track spending, and organize transactions.

Expenxify 2.0 to be rolled out soon!

## Features

- Add, edit, and delete expenses.
- Categorize expenses.
- Track payment modes and transaction dates.
- Store expense records in PostgreSQL.
- Simple and responsive user interface.

## Tech Stack

**Frontend:** React, Vite, CSS

**Backend:** Python, FastAPI, SQLAlchemy

**Database:** Supabase PostgreSQL

**Deployment:** Vercel (Frontend), Render (Backend)

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/BlackCop1956/Expenxify.git
cd Expenxify
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

```bash
# Windows
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside `backend/`:

```env
DATABASE_URL=your_supabase_postgresql_connection_string
```

Create database tables:

```bash
python -m app.create_tables
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend API: `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
```

Create a `.env` file:

```env
VITE_API_URL=http://localhost:8000
```

Start the frontend:

```bash
npm run dev
```

## Environment Variables

| Variable | Description |
|---|---|
| `DATABASE_URL` | Supabase PostgreSQL connection string |
| `VITE_API_URL` | Backend API base URL |

## Deployment

- Frontend: Vercel
- Backend: Render
- Database: Supabase PostgreSQL

---

**Note:** Never commit `.env` files or database credentials to GitHub.
