import os
from pathlib import Path

INSTALLED_APPS = [
    # Default Django apps...
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # your app:
    'chatapp',
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],  # Add custom dirs here if needed
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


ROOT_URLCONF = 'chatbot_project.urls'

BASE_DIR = Path(__file__).resolve().parent.parent

# ChatterBot doesn't require a special Django app, but you can configure
# where the chatterbot DB is stored. For example, use sqlite for dev:
CHATTERBOT_DATABASE_URI = os.environ.get('CHATTERBOT_DATABASE_URI', 'sqlite:///chatterbot.db')

STATIC_URL = '/static/'

DEBUG = True
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

SECRET_KEY = 'my-chatbot-secret-key-1234567890'
