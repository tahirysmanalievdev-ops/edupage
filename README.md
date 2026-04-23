# 📚 EduPage Dashboard

A full-stack web application that integrates with EduPage to display your student timetable and homework assignments in a beautiful, user-friendly dashboard.

## Features

✅ **Weekly Timetable** - View your schedule for the next 7 days  
✅ **Tomorrow's Homework** - See homework due tomorrow  
✅ **Secure Authentication** - Credentials stored server-side, never sent to frontend  
✅ **Smart Caching** - 10-minute cache to reduce API calls  
✅ **Responsive Design** - Works on desktop, tablet, and mobile  
✅ **Error Handling** - Graceful error messages for missing data  
✅ **Production Ready** - Deployable to Render, Heroku, or any platform

## Technology Stack

**Backend:**
- Django 4.2 (Python web framework)
- edupage_api (EduPage integration library)
- python-dotenv (Environment variable management)
- gunicorn (WSGI server)
- whitenoise (Static file serving)

**Frontend:**
- HTML5
- CSS3 (Modern, responsive design)
- Vanilla JavaScript (No heavy frameworks)

## Local Setup

### Prerequisites

- Python 3.8+
- pip (Python package manager)
- An EduPage account with student access

### Installation

1. **Clone the repository and navigate to the directory**
   ```bash
   cd /path/to/edupageTahir
   ```

2. **Create a Python virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Then edit `.env` with your EduPage credentials:
   ```
   EDU_USER=your_email@example.com
   EDU_PASS=your_password
   EDU_SUBDOMAIN=your_school_subdomain
   ```

   To find your subdomain, visit your EduPage dashboard URL:
   - Format: `https://SUBDOMAIN.edupage.org`
   - Example: If your URL is `https://myschool.edupage.org`, then `EDU_SUBDOMAIN=myschool`

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Collect static files**
   ```bash
   python manage.py collectstatic --noinput
   ```

7. **Start the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the dashboard**
   Open your browser and navigate to: `http://localhost:8000`

## Project Structure

```
edupageTahir/
├── manage.py                          # Django management script
├── requirements.txt                   # Python dependencies
├── .env                               # Environment variables (create from .env.example)
├── .env.example                       # Example environment variables
├── Procfile                           # Heroku/Render deployment configuration
├── render.yaml                        # Render-specific deployment config
│
├── edupage_dashboard/                 # Main Django project
│   ├── settings.py                    # Django settings (updated for production)
│   ├── urls.py                        # URL routing
│   ├── asgi.py                        # ASGI configuration
│   └── wsgi.py                        # WSGI configuration (for gunicorn)
│
└── dashboard/                         # Django app
    ├── views.py                       # API endpoints for timetable & homework
    ├── models.py                      # Database models (if needed)
    ├── apps.py                        # App configuration
    │
    ├── templates/
    │   └── dashboard/
    │       └── index.html             # Main dashboard page
    │
    └── static/
        └── dashboard/
            ├── css/
            │   └── style.css          # Dashboard styling
            └── js/
                └── app.js             # Frontend JavaScript
```

## API Endpoints

### GET `/`
Renders the main dashboard page.

### GET `/api/timetable/`
Fetches the user's timetable for the next 7 days.

**Response:**
```json
{
  "status": "success",
  "data": [
    {
      "date": "2024-06-12",
      "day_name": "Wednesday",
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
Fetches homework assignments (currently filters for tomorrow's homework).

**Response:**
```json
{
  "status": "success",
  "data": [
    {
      "title": "Complete chapter 5 exercises",
      "due_date": "2024-06-13",
      "timestamp": "2024-06-11T14:30:00",
      "is_due_tomorrow": true
    }
  ],
  "cached": false
}
```

### POST `/api/refresh/`
Manually refreshes the cache. Clears cached data so fresh data is fetched on next request.

**Response:**
```json
{
  "status": "success",
  "message": "Cache refreshed successfully"
}
```

## Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

```bash
# Required: EduPage Credentials
EDU_USER=your_email@example.com
EDU_PASS=your_password
EDU_SUBDOMAIN=your_school_subdomain

# Django Settings
DEBUG=True                              # Set to False in production
SECRET_KEY=your-secret-key-here        # Generate a secure key
ALLOWED_HOSTS=localhost,127.0.0.1      # Add your domain in production

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:8000

# Production Security (set to True when deploying)
SECURE_SSL_REDIRECT=False
SESSION_COOKIE_SECURE=False
CSRF_COOKIE_SECURE=False
```

### Caching

The application caches timetable and homework data for **10 minutes** to:
- Reduce API calls to EduPage
- Improve performance
- Lower server load

Clear cache manually using the "🔄 Refresh Data" button on the dashboard.

## Deployment

### Render Deployment (Recommended)

1. **Prepare your repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Create a Render account** at [render.com](https://render.com)

3. **Create a new Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Set up environment variables in Render dashboard:
     - `EDU_USER`: Your EduPage email
     - `EDU_PASS`: Your EduPage password
     - `EDU_SUBDOMAIN`: Your school subdomain
     - `SECRET_KEY`: Generate a secure key (use `secrets.token_urlsafe(50)`)
     - `ALLOWED_HOSTS`: Your Render domain (e.g., `your-app.onrender.com`)
     - `DEBUG`: Set to `False`
     - Security flags set to `True` for HTTPS

4. **Deploy**
   - Render will automatically detect the `Procfile` and `render.yaml`
   - Your app will be deployed and accessible at the provided URL

### Heroku Deployment

1. **Install Heroku CLI** and login
   ```bash
   heroku login
   ```

2. **Create a Heroku app**
   ```bash
   heroku create your-app-name
   ```

3. **Set environment variables**
   ```bash
   heroku config:set EDU_USER=your_email@example.com
   heroku config:set EDU_PASS=your_password
   heroku config:set EDU_SUBDOMAIN=your_subdomain
   heroku config:set SECRET_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(50))')
   heroku config:set DEBUG=False
   heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
   ```

4. **Deploy**
   ```bash
   git push heroku main
   ```

5. **Check logs**
   ```bash
   heroku logs --tail
   ```

### Traditional Server Deployment

1. **Install Python and dependencies**
   ```bash
   sudo apt-get update
   sudo apt-get install python3 python3-pip python3-venv
   ```

2. **Clone your repository and set up**
   ```bash
   git clone your-repo
   cd your-repo
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py collectstatic --noinput
   ```

3. **Configure Nginx as reverse proxy**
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
           alias /path/to/staticfiles/;
       }
   }
   ```

4. **Run with Gunicorn**
   ```bash
   gunicorn edupage_dashboard.wsgi:application --bind 0.0.0.0:8000 --workers 4
   ```

5. **Use systemd service** (recommended)
   Create `/etc/systemd/system/edupage.service`:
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

   Then enable and start:
   ```bash
   sudo systemctl enable edupage
   sudo systemctl start edupage
   ```

## Security Notes

### Credential Management

⚠️ **CRITICAL**: Never commit credentials to git!

- EduPage credentials are stored in `.env` file
- `.env` is listed in `.gitignore` (create if not present)
- Frontend never sees credentials
- All authentication happens server-side
- Each request uses the server's EduPage session

### Production Checklist

- [ ] Set `DEBUG = False` in production
- [ ] Generate a strong `SECRET_KEY`
- [ ] Set `SECURE_SSL_REDIRECT = True` if using HTTPS
- [ ] Set `SESSION_COOKIE_SECURE = True` for HTTPS
- [ ] Set `CSRF_COOKIE_SECURE = True` for HTTPS
- [ ] Update `ALLOWED_HOSTS` with your domain
- [ ] Use environment variables for all secrets
- [ ] Enable HTTPS/SSL certificate
- [ ] Keep dependencies updated
- [ ] Monitor logs for errors

## Troubleshooting

### "Missing EduPage credentials"
**Solution:** Check that `.env` file exists and contains valid EduPage credentials.

### "Login failed" or "Invalid credentials"
**Solution:** 
1. Verify your EduPage email/password are correct
2. Check if your account is locked or requires 2FA
3. Ensure the subdomain matches your school's URL

### "No data available"
**Solution:**
1. Check if you have classes scheduled for the requested dates
2. Ensure your EduPage account has data for the current period
3. Try refreshing the cache with the "Refresh Data" button

### Static files not loading in production
**Solution:** Run `python manage.py collectstatic --noinput` before deploying

### Slow performance
**Solution:**
1. Check cache settings (currently 10 minutes)
2. Verify EduPage API is responding quickly
3. Consider increasing cache timeout if API is slow

## Customization

### Change Cache Duration
Edit `edupage_dashboard/settings.py`:
```python
'TIMEOUT': 600,  # Change to 300 for 5 minutes, 1800 for 30 minutes
```

### Modify Timetable Display
Edit `dashboard/views.py` in the `get_timetable()` function to customize the returned data format.

### Customize Styling
Edit `dashboard/static/dashboard/css/style.css` to match your preferences.

### Add More Features
Possible additions:
- Grades display
- Class messages
- Lunch menu
- Announcements
- Custom notifications

## Contributing

Contributions are welcome! Feel free to submit pull requests or open issues.

## License

MIT License - Feel free to use this project for personal or educational purposes.

## Support

For issues with the EduPage API integration, visit: [edupage-api Documentation](https://github.com/loumadev/EduPage-API)

For Django documentation: [Django Docs](https://docs.djangoproject.com/)

## Disclaimer

This project is not affiliated with EduPage or any educational institution. Use at your own risk. Ensure compliance with your institution's terms of service regarding API usage.

---

**Last Updated:** April 2024  
**Version:** 1.0.0
