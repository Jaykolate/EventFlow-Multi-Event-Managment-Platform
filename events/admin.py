from django.contrib import admin
from .models import Event, Ticket

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    # This controls which columns show up in the list view
    list_display = ('title', 'organizer', 'date', 'location', 'capacity')
    # This adds a search bar to the admin
    search_fields = ('title', 'location', 'description')
    # This adds a filter sidebar
    list_filter = ('date', 'organizer')

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('event', 'attendee', 'is_checked_in', 'booked_at')
    list_filter = ('is_checked_in', 'event')
    search_fields = ('attendee__username', 'qr_code_data')