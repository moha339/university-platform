# QUICK START GUIDE

Get the University Admissions Platform running locally in 10 minutes!

## Prerequisites ✓

- Python 3.10+
- Node.js 18+
- PostgreSQL 14+ (installed and running)
- Git

## Step 1: Clone & Setup Project (2 min)

```bash
cd university-platform
```

## Step 2: Backend Setup (4 min)

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env  # Windows
# or
cp .env.example .env  # Mac/Linux

# Edit .env - update PostgreSQL credentials
# Open .env in your editor and set:
# DEBUG=True
# DB_NAME=university_admissions  (create this database first)
# DB_USER=your_postgres_username
# DB_PASSWORD=your_postgres_password
# DB_HOST=localhost

# Create database (in PostgreSQL terminal or GUI)
# CREATE DATABASE university_admissions;

# Run migrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser
# Follow prompts to set email and password

# Start Django
python manage.py runserver
```

Backend is now running at: **http://localhost:8000**
Admin dashboard at: **http://localhost:8000/admin**

## Step 3: Frontend Setup (2 min)

```bash
cd ../frontend

# Install dependencies
npm install

# Copy environment file
copy .env.local.example .env.local  # Windows
# or
cp .env.local.example .env.local  # Mac/Linux

# Start frontend
npm run dev
```

Frontend is now running at: **http://localhost:3000**

## ✅ You're Done!

| Service | URL | Username | Password |
|---------|-----|----------|----------|
| Frontend | http://localhost:3000 | - | - |
| Backend API | http://localhost:8000/api/v1 | - | - |
| Django Admin | http://localhost:8000/admin | (created above) | (created above) |
| API Docs | http://localhost:8000/api/docs | - | - |

## 🚀 Next Steps

1. **Add Sample Data**: Use Django admin to create universities and programs
2. **Test Login**: Register a student account on the frontend
3. **Explore APIs**: Check API documentation at http://localhost:8000/api/docs

## 🆘 Troubleshooting

### PostgreSQL Connection Error
```
Error: could not connect to server: No such file or directory
```
**Solution**: Make sure PostgreSQL is running and credentials in .env are correct.

### Port Already in Use
```
Error: Address already in use
```
**Solution**: Change port in startup command:
```bash
python manage.py runserver 8001  # Different port
npm run dev -- -p 3001           # Different frontend port
```

### Missing Migrations
```
Error: no such table: auth_user
```
**Solution**: Run migrations again:
```bash
python manage.py migrate
```

### Node Dependencies Issue
```bash
npm cache clean --force
npm install
```

## 📚 Useful Commands

### Backend

```bash
# Run tests
pytest

# Create Django migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Django shell (interactive Python)
python manage.py shell

# Flush database (WARNING: deletes all data)
python manage.py flush
```

### Frontend

```bash
# Run tests
npm run test

# Format code
npm run format

# Build for production
npm run build

# Start production build
npm start
```

## 🐳 Using Docker (Alternative)

If you have Docker installed:

```bash
docker-compose up -d

# First time only - run migrations:
docker-compose exec backend python manage.py migrate
docker-compose exec backend python manage.py createsuperuser
```

Then access:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- Admin: http://localhost:8000/admin

Stop: `docker-compose down`

## 📞 Need Help?

Check:
1. Frontend logs: Look at browser console (F12)
2. Backend logs: Terminal where you ran `python manage.py runserver`
3. README.md for detailed documentation
4. Check `.env` files are properly configured

---

**Happy coding! 🎉**
