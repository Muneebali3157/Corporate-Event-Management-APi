# Corporate Event Management API

A RESTful API for managing corporate events, built with **FastAPI**, **SQLAlchemy**, and **Neon PostgreSQL**. This project provides CRUD (Create, Read, Update, Delete) operations for event management.

## 🚀 Features

- Create new corporate events
- Retrieve all events
- Retrieve a specific event by ID
- Update existing event details
- Delete events
- Asynchronous database operations
- PostgreSQL database integration using Neon
- Interactive API documentation with Swagger UI
- Request and response validation using Pydantic

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| SQLAlchemy | ORM and database operations |
| Neon PostgreSQL | Cloud database |
| Asyncpg | Asynchronous PostgreSQL driver |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Corporate-Event-Management-API/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── db.py
│   ├── models.py
│   ├── schemas.py
│   ├── services.py
│   └── routes.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Muneebali3157/Corporate-Event-Management-APi.git
```

Navigate to the project directory:

```bash
cd Corporate-Event-Management-APi
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
DATABASE_URL=postgresql+asyncpg://username:password@your-neon-host/database
```

Replace the values with your Neon PostgreSQL connection details.

**Important:** Never commit your `.env` file or expose your database credentials publicly.

### 5. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will run locally at:

```text
http://127.0.0.1:8000
```

## 📖 API Documentation

FastAPI provides interactive documentation to explore and test the API.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## 🔗 API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/events/` | Create a new event |
| GET | `/events/` | Retrieve all events |
| GET | `/events/{event_id}` | Retrieve an event by ID |
| PUT | `/events/{event_id}` | Update an existing event |
| DELETE | `/events/{event_id}` | Delete an event |

## 🧪 Testing

API endpoints can be tested using:

- Swagger UI
- Postman
- HTTP clients

Swagger UI provides an interactive interface for sending requests and viewing responses.

## 🗄️ Database

The project uses **Neon PostgreSQL**, a cloud-hosted PostgreSQL database.

SQLAlchemy is used for ORM-based database operations, while Asyncpg provides asynchronous database connectivity.

## 🎯 Project Objective

The objective of this project is to develop a backend REST API for corporate event management, demonstrating API development, database integration, asynchronous programming, CRUD operations, and software development practices.

## 🔮 Future Enhancements

- Angular frontend dashboard
- User authentication and authorization
- Event registration and participant management
- Event search and filtering
- Pagination
- Event categories
- Deployment to a cloud platform

## 👨‍💻 Author

**Muneeb Ali**

Final Year Student | Python & FastAPI Developer

---

⭐ If you find this project useful, feel free to star the repository.
