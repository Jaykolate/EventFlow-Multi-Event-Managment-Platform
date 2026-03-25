from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from events import views as event_views

urlpatterns = [
    path('admin/', admin.site.urls), # Standard Django Admin
    
    # Auth System
    path('accounts/signup/', event_views.signup, name='signup'),
    path('accounts/', include('django.contrib.auth.urls')), 
    
    # The Event App (Delegating everything else)
    path('', include('events.urls')), 
]

# Serves images from Cloudinary/Media during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)