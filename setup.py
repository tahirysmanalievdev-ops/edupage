#!/usr/bin/env python
"""
Setup script for EduPage Dashboard.

This script helps with initial setup and configuration.
Usage: python setup.py
"""

import os
import sys
import secrets
from pathlib import Path

def create_env_file():
    """Create .env file if it doesn't exist."""
    env_path = Path('.env')
    env_example_path = Path('.env.example')
    
    if env_path.exists():
        print('✓ .env file already exists')
        return
    
    if env_example_path.exists():
        with open(env_example_path, 'r') as f:
            env_content = f.read()
        
        with open(env_path, 'w') as f:
            f.write(env_content)
        print('✓ Created .env file from .env.example')
    else:
        print('! .env.example not found, skipping .env creation')

def generate_secret_key():
    """Generate a secure Django secret key."""
    return secrets.token_urlsafe(50)

def update_env_secret_key():
    """Update SECRET_KEY in .env file."""
    env_path = Path('.env')
    if not env_path.exists():
        print('! .env file not found')
        return
    
    with open(env_path, 'r') as f:
        lines = f.readlines()
    
    secret_key = generate_secret_key()
    updated = False
    
    for i, line in enumerate(lines):
        if line.startswith('SECRET_KEY='):
            lines[i] = f'SECRET_KEY={secret_key}\n'
            updated = True
            break
    
    if updated:
        with open(env_path, 'w') as f:
            f.writelines(lines)
        print(f'✓ Updated SECRET_KEY in .env')
    else:
        print('! SECRET_KEY not found in .env')

def print_setup_instructions():
    """Print setup instructions."""
    print("""
╔════════════════════════════════════════════════════════════════╗
║        EduPage Dashboard - Setup Instructions                   ║
╚════════════════════════════════════════════════════════════════╝

Next steps:

1. Edit .env file with your EduPage credentials:
   nano .env  (or your preferred editor)

   Required fields:
   - EDU_USER: Your EduPage email/username
   - EDU_PASS: Your EduPage password
   - EDU_SUBDOMAIN: Your school subdomain (without edupage.org)
   
   Example:
   EDU_USER=student@example.com
   EDU_PASS=mypassword123
   EDU_SUBDOMAIN=myschool

2. Install Python dependencies:
   pip install -r requirements.txt

3. Run migrations:
   python manage.py migrate

4. Collect static files:
   python manage.py collectstatic --noinput

5. Start development server:
   python manage.py runserver

6. Open your browser and navigate to:
   http://localhost:8000

For deployment instructions, see README.md
    """)

def main():
    """Run setup."""
    print("""
╔════════════════════════════════════════════════════════════════╗
║        EduPage Dashboard - Initial Setup                        ║
╚════════════════════════════════════════════════════════════════╝
    """)
    
    print('Running setup...\n')
    
    create_env_file()
    update_env_secret_key()
    
    print('\n✓ Setup complete!')
    print_setup_instructions()

if __name__ == '__main__':
    main()
