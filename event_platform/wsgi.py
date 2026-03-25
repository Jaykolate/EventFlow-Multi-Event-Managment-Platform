import os
from django.core.wsgi import get_wsgi_application

# Ensure 'event_platform.settings' matches your project folder name
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'event_platform.settings')

application = get_wsgi_application()