import os
from pathlib import Path

# 1. Add this at the top to read the .env file
# Note: In this lab environment, the variables are often pre-loaded, 
# but this is the standard way to do it:
from dotenv import load_dotenv
load_dotenv() 

# ... (keep your existing BASE_DIR code) ...

# 2. Update your Secret Key to use the environment variable
SECRET_KEY = os.environ.get('SECRET_KEY', 'fallback-key-if-not-found')

# 3. Update your Database section
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'postgres',
        'USER': 'postgres',
        'PASSWORD': os.environ.get('DB_PASSWORD'), 
        'HOST': 'postgres',
        'PORT': '5432',
    }
}
