from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_list, name='event_list'),
    path('event/new/', views.create_event, name='create_event'),
    path('event/<int:pk>/', views.event_detail, name='event_detail'),
    path('event/<int:event_id>/book/', views.book_ticket, name='book_ticket'),
    
    # --- ADD THESE TWO LINES ---
    path('dashboard/', views.organizer_dashboard, name='organizer_dashboard'),
    path('event/manage/<int:event_id>/', views.event_manage, name='event_manage'),
    path('ticket/toggle/<int:ticket_id>/', views.toggle_checkin, name='toggle_checkin'),
    # ---------------------------

    path('wallet/', views.my_tickets, name='my_tickets'),
    
    path('scanner/<int:event_id>/', views.scanner_view, name='scanner'),
    path('api/checkin/<str:qr_data>/', views.checkin_api, name='checkin_api'),
]