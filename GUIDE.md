# 📱 EduPage Dashboard - Modern Mobile App

A beautiful, modern mobile-first student dashboard built with Django and vanilla JavaScript. Displays your EduPage timetable, homework assignments, and grades in real-time.

## ✨ Features

- 📅 **Weekly Timetable** - View your complete schedule with lesson details
- 📝 **Homework Tracker** - See all upcoming homework with due dates
- 📊 **Grades Overview** - Check your grades organized by subject
- 🎨 **Mobile-First Design** - Optimized for phones, tablets, and desktops
- ⚡ **Smart Caching** - Fast loading with 10-minute cache
- 🔒 **Secure** - Credentials stored server-side only
- 🌙 **Dark Mode Support** - Automatic dark mode on supported devices
- 📡 **Real-Time Updates** - One-tap refresh button

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- EduPage account (student)

### Installation

1. **Navigate to project directory**
   ```bash
   cd /Users/tahirysmanaliev/Desktop/edupageTahir
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   # Edit .env file with your EduPage credentials
   # EDU_USER=your_email@example.com
   # EDU_PASS=your_password
   # EDU_SUBDOMAIN=your_school_subdomain (from your_school.edupage.org)
   ```

5. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

6. **Collect static files**
   ```bash
   python manage.py collectstatic --noinput
   ```

7. **Start development server**
   ```bash
   python manage.py runserver
   ```

8. **Open browser**
   Visit `http://localhost:8000`

## 📁 Project Structure

```
edupageTahir/
├── manage.py                    # Django management
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables (your credentials)
├── .gitignore                   # Git ignore rules
├── Procfile                     # Deployment config
├── render.yaml                  # Render deployment config
├── README.md                    # This file
│
├── edupage_dashboard/           # Main Django project
│   ├── settings.py              # Configuration
│   ├── urls.py                  # URL routing
│   ├── asgi.py                  # ASGI config
│   └── wsgi.py                  # WSGI config (for Gunicorn)
│
├── dashboard/                   # Django app
│   ├── views.py                 # API endpoints
│   ├── edupage_utils.py         # EduPage integration
│   ├── templates/
│   │   └── dashboard/
│   │       └── index.html       # Main page
│   └── static/
│       └── dashboard/
│           ├── css/
│           │   └── style.css    # Mobile-first styling
│           └── js/
│               └── app.js       # Frontend JavaScript
│
└── staticfiles/                 # Compiled static files
```

## 🎨 Design Features

### Mobile-First Approach
- Optimized for iPhone, Android, and tablets
- Touch-friendly buttons and spacing
- Smooth animations and transitions
- Responsive typography

### Modern UI/UX
- Clean, minimal aesthetic
- Purple gradient background
- Card-based layout
- Intuitive navigation
- Clear error messages
- Loading states

### Accessibility
- Semantic HTML
- ARIA labels
- High contrast colors
- Keyboard navigation
- Reduced motion support

## 🔌 API Endpoints

### GET `/`
Main dashboard page

### GET `/api/timetable/`
Get your schedule for the next 7 days
```json
{
  "status": "success",
  "data": [
    {
      "date": "2026-04-21",
      "day_name": "Monday",
      "lessons": [
        {
          "period": 1,
          "subject": "Mathematics",
          "teacher": "Mr. Smith",
          "classroom": "Room 101",
          "start_time": "08:00",
          "end_time": "09:00"
        }
      ]
    }
  ],
  "cached": false
}
```

### GET `/api/homework/`
Get all homework assignments (sorted by due date)
```json
{
  "status": "success",
  "data": [
    {
      "title": "Complete chapter 5 exercises",
      "due_date": "2026-04-22",
      "timestamp": "2026-04-21T14:30:00"
    }
  ],
  "cached": false
}
```

### GET `/api/grades/`
Get all grades organized by subject
```json
{
  "status": "success",
  "data": [
    {
      "subject": "Mathematics",
      "grades": [
        {
          "title": "Midterm Exam",
          "value": "85%",
          "type": "percentage",
          "timestamp": "2026-04-15T10:00:00"
        }
      ]
    }
  ],
  "cached": false
}
```

### POST `/api/refresh/`
Clear cache and refresh all data

## ⚙️ Configuration

### Environment Variables

Create `.env` file:
```bash
# EduPage Credentials (Required)
EDU_USER=your_email@example.com
EDU_PASS=your_password
EDU_SUBDOMAIN=school_subdomain

# Django Settings
DEBUG=True                              # False in production
SECRET_KEY=your-secret-key-here        # Generate unique key
ALLOWED_HOSTS=localhost,127.0.0.1      # Add your domain

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:8000

# Security (set to True in production with HTTPS)
SECURE_SSL_REDIRECT=False
SESSION_COOKIE_SECURE=False
CSRF_COOKIE_SECURE=False
```

### Caching

**Timetable & Homework:** 10 minutes  
**Grades:** 30 minutes

Change cache duration in `dashboard/views.py`:
```python
cache.set(cache_key, data, 600)  # 600 seconds = 10 minutes
```

## 🚢 Deployment

### Render (Recommended)

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Create Render account** at [render.com](https://render.com)

3. **Create Web Service**
   - Connect GitHub repository
   - Set environment variables:
     - `EDU_USER`: Your email
     - `EDU_PASS`: Your password
     - `EDU_SUBDOMAIN`: School subdomain
     - `SECRET_KEY`: Generate with `python -c "import secrets; print(secrets.token_urlsafe(50))"`
     - `DEBUG`: `False`
     - `ALLOWED_HOSTS`: Your Render domain
     - Security flags: Set to `True`

4. **Deploy**
   - Click Deploy
   - Wait for build to complete
   - Visit your app URL

### Heroku

```bash
# Install Heroku CLI
heroku login
heroku create your-app-name

# Set config variables
heroku config:set EDU_USER=your_email@example.com
heroku config:set EDU_PASS=your_password
heroku config:set EDU_SUBDOMAIN=school_subdomain
heroku config:set SECRET_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(50))')
heroku config:set DEBUG=False

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

### Custom Server (Ubuntu/Debian)

```bash
# Install system dependencies
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv nginx

# Clone and setup
git clone your-repo
cd your-repo
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure environment
cp .env.example .env
nano .env  # Edit with your credentials

# Run migrations
python manage.py migrate
python manage.py collectstatic --noinput

# Create systemd service
sudo nano /etc/systemd/system/edupage.service
```

Add to `edupage.service`:
```ini
[Unit]
Description=EduPage Dashboard
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/edupageTahir
ExecStart=/path/to/venv/bin/gunicorn edupage_dashboard.wsgi:application --bind 0.0.0.0:8000

[Install]
WantedBy=multi-user.target
```

Then:
```bash
sudo systemctl daemon-reload
sudo systemctl enable edupage
sudo systemctl start edupage

# Configure Nginx (reverse proxy)
sudo nano /etc/nginx/sites-available/default
```

Add:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static/ {
        alias /path/to/edupageTahir/staticfiles/;
    }
}
```

Restart Nginx:
```bash
sudo systemctl restart nginx
```

## 🐛 Troubleshooting

### "Missing EduPage credentials"
- Ensure `.env` file exists in project root
- Check that `EDU_USER`, `EDU_PASS`, and `EDU_SUBDOMAIN` are set
- Verify credentials are correct (case-sensitive)

### "Login failed" or "Invalid credentials"
- Double-check your EduPage email and password
- Ensure your account isn't locked
- Try logging into EduPage website directly
- Check if 2FA is enabled (not currently supported)

### "No data available"
- Verify you're an active student with classes
- Check if it's a weekend or holiday (no classes scheduled)
- Try refreshing data with the refresh button
- Check browser console for error messages

### Static files not loading
```bash
python manage.py collectstatic --clear --noinput
```

### Server won't start
```bash
# Check for port conflicts
lsof -i :8000

# Check for database issues
python manage.py migrate

# Check logs
python manage.py runserver --verbosity 2
```

## 🔐 Security

### Best Practices

1. **Never commit `.env`** - It's in `.gitignore`
2. **Use environment variables** - All secrets from env vars
3. **Keep dependencies updated** - Run `pip install --upgrade -r requirements.txt`
4. **Enable HTTPS** - Use SSL certificate in production
5. **Change SECRET_KEY** - Generate random key for production
6. **Use strong passwords** - EduPage account security is important

### Production Checklist

- [ ] `DEBUG = False` in settings
- [ ] Unique `SECRET_KEY` set
- [ ] `ALLOWED_HOSTS` updated with your domain
- [ ] HTTPS/SSL enabled
- [ ] All environment variables set correctly
- [ ] Database migrations run
- [ ] Static files collected
- [ ] Error logging configured
- [ ] Regular backups enabled
- [ ] Dependencies up to date

## 📊 Performance

- **First Load:** ~1-2 seconds
- **Cached Loads:** ~500ms
- **Timetable Cache:** 10 minutes
- **Grades Cache:** 30 minutes
- **Static File Size:** ~50KB (CSS + JS)

## 🎯 Roadmap

Potential future features:
- [ ] Push notifications for new homework
- [ ] Class messages
- [ ] Lunch menu
- [ ] Event calendar
- [ ] Attendance tracking
- [ ] Notes/annotations
- [ ] Dark mode toggle
- [ ] Multiple user support
- [ ] Export grades as PDF
- [ ] Study reminders

## 🤝 Contributing

Feel free to fork, improve, and submit pull requests!

## 📄 License

MIT License - Use freely for personal/educational projects

## ⚠️ Disclaimer

This is an unofficial project not affiliated with EduPage. Use responsibly and in accordance with your school's acceptable use policy.

---

**Questions or Issues?** Check the troubleshooting section or review the browser console for error details.

**Created with ❤️ for students by students**
