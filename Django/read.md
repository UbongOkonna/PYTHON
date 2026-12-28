# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install Django
pip install django

# check the version
python -m django --version

# Create Django project
django-admin startproject core

# Enter project directory
cd core

# Create application
python manage.py startapp produts

# Run development server
python manage.py runserver

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
