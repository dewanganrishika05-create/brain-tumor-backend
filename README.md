

\# Brain Tumor Detection Backend



Backend APIs for the Brain Tumor Detection System built using FastAPI and Python.



\## Features



\- FastAPI backend

\- Health check API

\- User registration API

\- SQLite database integration

\- User data retrieval

\- Input validation



\## Requirements



\- Python 3.10+

\- FastAPI

\- Uvicorn

\- Pydantic



\## Installation



Install dependencies:



```bash

pip install -r requirements.txt

```



\## Run the Server



```bash

uvicorn main:app --reload

```



\## API Documentation



Open in browser:



http://127.0.0.1:8000/docs



\## Available APIs



| Method | Endpoint | Description |

|--------|----------|-------------|

| GET | / | Home |

| GET | /health | Health check |

| POST | /user | Save user |

| GET | /users | Get all users |



\## Database



SQLite database is used to store user records.



