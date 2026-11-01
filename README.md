# Stroll Splash API

A backend service for the Stroll mobile application's splash screen.

The project aims to provide a flexible way to manage the content displayed on the application's splash screen.

## Running Locally

### Prerequisites

- Python 3.12

### Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Start the Server

```bash
uvicorn app.main:app --reload
```

Server running on `http://127.0.0.1:8000`

Swagger documentation on `http://127.0.0.1:8000/docs`