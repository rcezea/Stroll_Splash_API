# Stroll Splash API

A backend service for the Stroll mobile application's dynamic splash screen and campaign management.

## Explanation

- **Dynamic Content Delivery:** The mobile app fetches splash video details from the API. This will allow the design or database team to add, update, or replace videos without requiring an app update.
- **Campaign Management:** Supports the default video collection as well as scheduled campaigns for special events.
- **Architecture:** Built with FastAPI and SQLAlchemy, with the code organised into separate modules for different responsibilities.

## Assumptions

1. There will always be a `default` campaign with an `ACTIVE` status.
2. Special campaigns take priority over the default campaign.
3. The mobile app calls `GET /splash` to retrieve the selected splash video.
4. Videos are selected randomly from the chosen campaign.
5. Special campaigns will not overlap.
6. If no eligible campaign or active video is available, the API returns a `404` response.
7. Video files are hosted externally. The API returns their details and URLs rather than the actual files.

## Running the Project

### Prerequisites

- Python 3.12 (for running locally)
- Docker and Docker Compose (for running with Docker)

### Running with Docker

1. Create a `.env` file in the project root with your database credentials:

   ```env
   POSTGRES_DB=stroll_splash
   POSTGRES_USER=postgres
   POSTGRES_PASSWORD=your_secure_password
   ```

2. Build and start the containers:
   ```bash
    docker compose up --build
    ```

### Running Locally
1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate
   ```

2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the server:
   ```bash
   uvicorn app.main:app --reload
   ```

### Endpoints and Documentation
- Base URL: `http://127.0.0.1:8000`
- Health Check: `http://127.0.0.1:8000/health`
- API Documentation: `http://127.0.0.1:8000/docs`
