# Simple Social

A full-stack social media platform built with FastAPI and Streamlit, featuring user authentication, media uploads, and a social feed.

## Features

- 🔐 **User Authentication**: JWT-based authentication with registration, login, and password reset
- 📸 **Media Upload**: Upload images (PNG, JPG, JPEG) and videos (MP4, AVI, MOV, MKV, WEBM)
- 🏠 **Social Feed**: View posts from all users with captions and timestamps
- 🎨 **ImageKit Integration**: Automatic media optimization and transformation
- 🗑️ **Post Management**: Delete your own posts with ownership validation
- 💬 **Captions**: Add captions to your posts with overlay support

## Tech Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **FastAPI Users**: Authentication and user management
- **SQLAlchemy**: Async ORM for database operations
- **SQLite**: Lightweight database (with GUID support for UUID compatibility)
- **ImageKit**: Media storage and transformation service
- **Uvicorn**: ASGI server

### Frontend
- **Streamlit**: Interactive web application framework
- **Requests**: HTTP library for API communication

## Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) package manager (or pip)
- ImageKit account and API credentials

## Installation

1. **Clone the repository** (or navigate to the project directory):
   ```bash
   cd fastapi-demo
   ```

2. **Install dependencies using uv**:
   ```bash
   uv sync
   ```

   Or using pip:
   ```bash
   pip install -e .
   ```

3. **Set up environment variables**:
   
   Create a `.env` file in the project root with your ImageKit credentials:
   ```env
   IMAGEKIT_PRIVATE_KEY=your_private_key_here
   IMAGEKIT_PUBLIC_KEY=your_public_key_here
   IMAGEKIT_URL=your_url_endpoint_here
   ```

   You can get these credentials from your [ImageKit dashboard](https://imagekit.io/dashboard).

## Running the Application

### Start the Backend Server

In one terminal, start the FastAPI server:

```bash
# Using uv
uv run python main.py

# Or using python directly (if dependencies are installed)
python main.py
```

The API will be available at `http://localhost:8000`
- API documentation: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

### Start the Frontend

In another terminal, start the Streamlit frontend:

```bash
# Using uv
uv run streamlit run frontend.py

# Or using streamlit directly
streamlit run frontend.py
```

The frontend will be available at `http://localhost:8501`

## API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/jwt/login` - Login and get JWT token
- `POST /auth/forgot-password` - Request password reset
- `POST /auth/reset-password` - Reset password with token
- `POST /auth/verify` - Verify user email
- `GET /users/me` - Get current user info (requires authentication)

### Posts
- `POST /upload` - Upload a media file with caption (requires authentication)
- `GET /feed` - Get all posts in reverse chronological order (requires authentication)
- `DELETE /post/{post_id}` - Delete a post (requires authentication, owner only)

## Project Structure

```
fastapi-demo/
├── app/
│   ├── __init__.py
│   ├── app.py          # FastAPI application and routes
│   ├── db.py           # Database models and session management
│   ├── users.py        # User authentication configuration
│   ├── schemas.py      # Pydantic models
│   └── images.py       # ImageKit configuration
├── frontend.py         # Streamlit frontend application
├── main.py             # Application entry point
├── pyproject.toml      # Project dependencies
├── .env                # Environment variables (create this)
└── README.md           # This file
```

## Usage

1. **Start both servers** (backend and frontend) as described above

2. **Register/Login**:
   - Enter your email and password
   - Click "Sign Up" to create an account or "Login" to sign in

3. **Upload Content**:
   - Navigate to "📸 Upload" in the sidebar
   - Choose an image or video file
   - Add an optional caption
   - Click "Share" to upload

4. **View Feed**:
   - Navigate to "🏠 Feed" in the sidebar
   - See all posts from all users
   - Delete your own posts using the delete button

## Database

The application uses SQLite with a custom `GUID` TypeDecorator to handle UUID compatibility. The database file (`test.db`) is automatically created on first run.

**Note**: The database is recreated on each startup. For production, consider using PostgreSQL and updating the `DATABASE_URL` in `app/db.py`.

## Development

### Database Schema

- **User**: Managed by FastAPI Users (includes id, email, hashed_password, etc.)
- **Post**: 
  - `id` (UUID, primary key)
  - `user_id` (UUID, foreign key to User)
  - `caption` (Text, optional)
  - `url` (String, ImageKit URL)
  - `file_type` (String: "image" or "video")
  - `file_name` (String)
  - `created_at` (DateTime)

## License

This project is open source and available for personal and educational use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

