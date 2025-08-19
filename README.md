
# Flask Document Management System (Mini Google Drive)

A real-world Flask project to manage and share documents securely: user authentication, uploads, folders, sharing, and search functionality.

## Features
- User authentication (register, login, logout) with hashed passwords
- Upload documents (PDF, Word, Images, Excel, TXT) with size/type validation
- Organize files into folders (nested folders supported)
- Share documents with other users (view/download permission)
- Search documents by filename, title, or description
- Download protected by permission checks
- SQLite by default; easily switch to PostgreSQL
- Flask-Migrate for database migrations
- `.env` support and production-ready config structure

## Tech Stack
- Python, Flask, Flask-Login, Flask-WTF, SQLAlchemy, Flask-Migrate
- HTML/Jinja templates + vanilla CSS/JS
- Local file storage (uploads) with optional S3 support

## Project Structure
```
flask_doc_manager/
├── app/
│   ├── __init__.py        # App factory, DB, Login manager
│   ├── models.py          # User, Document, Folder, DocumentShare
│   ├── forms.py           # WTForms for auth, uploads, sharing, search
│   ├── routes.py          # Main blueprint (dashboard, folders, uploads, sharing)
│   ├── auth_routes.py     # Auth blueprint (register/login/logout)
│   ├── storage.py         # Local storage + optional S3 stub
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── folder.html
│   │   ├── upload.html
│   │   ├── shared_with_me.html
│   │   └── search.html
│   └── static/
│       └── css/styles.css
├── migrations/            # Flask-Migrate migration files
├── run.py
├── config.py
├── requirements.txt
├── .env.example
├── README.md
└── .gitignore
```

## Quick Start
1. Clone the project
```bash
git clone git@github.com:zainchodry/flask_doc_manager.git
cd flask_doc_manager
```
2. Create virtual environment and install dependencies
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```
3. Copy the `.env.example` to `.env` and configure
```bash
cp .env.example .env
```
4. Initialize database
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```
5. Run the application
```bash
flask run
```
Open http://127.0.0.1:5000 in your browser.

## Security
- All downloads are permission-checked (owner or shared user)
- File names sanitized and stored with UUID to prevent collisions
- Maximum file size controlled via `MAX_CONTENT_LENGTH`
- CSRF protection enabled on all forms

## Optional Features
- Folder system (nested folders)
- Sharing documents with other users
- Full-text search (PostgreSQL `TSVECTOR` or Whoosh)
- Cloud storage (Amazon S3 integration)

## License
MIT