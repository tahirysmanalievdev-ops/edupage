#!/bin/bash

# EduPage Dashboard Setup Script

echo "🚀 EduPage Dashboard Setup"
echo "=========================="
echo ""
echo "Please provide your EduPage credentials:"
echo ""

# Check if .env exists
if [ -f .env ]; then
    echo "Found existing .env file"
    read -p "Do you want to update it? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Skipping .env update"
        exit 0
    fi
fi

# Read credentials from user
read -p "Enter your EduPage email: " edu_user
read -sp "Enter your EduPage password: " edu_pass
echo ""
read -p "Enter your school subdomain (e.g., 'myschool' from myschool.edupage.org): " edu_subdomain

# Create or update .env file
cat > .env << EOF
# EduPage Credentials
EDU_USER=$edu_user
EDU_PASS=$edu_pass
EDU_SUBDOMAIN=$edu_subdomain

# Django Settings
DEBUG=True
SECRET_KEY=django-insecure-local-development-key
ALLOWED_HOSTS=localhost,127.0.0.1

# CORS Settings
CORS_ALLOWED_ORIGINS=http://localhost:8000,http://127.0.0.1:8000

# Production Settings (set to True in production)
SECURE_SSL_REDIRECT=False
SESSION_COOKIE_SECURE=False
CSRF_COOKIE_SECURE=False
EOF

echo ""
echo "✅ .env file created/updated successfully!"
echo ""
echo "Next steps:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Start the development server: python manage.py runserver"
echo "3. Open http://localhost:8000 in your browser"
echo ""
