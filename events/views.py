
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import EventForm
from .models import Event, Ticket
import uuid
from django.db.models import Q
from django.http import JsonResponse


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, 'events/event_detail.html', {'event': event})


@login_required
def book_ticket(request, event_id):
    if request.method == "POST":
        event = get_object_or_404(Event, id=event_id)
        
        # Check if user already has a ticket
        exists = Ticket.objects.filter(event=event, attendee=request.user).exists()
        
        if not exists and event.tickets.count() < event.capacity:
            Ticket.objects.create(
                event=event,
                attendee=request.user,
                qr_code_data=str(uuid.uuid4()) # Unique string for QR
            )
            # You could add a success message here
            return redirect('my_tickets') 
            
    return redirect('event_detail', pk=event_id)

@login_required
def my_tickets(request):
    # Fetch tickets for the current user
    tickets = Ticket.objects.filter(attendee=request.user).select_related('event').order_by('-booked_at')
    return render(request, 'events/my_tickets.html', {'tickets': tickets})


@login_required
def create_event(request):
    if request.method == "POST":
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()
            return redirect('event_list')
    else:
        form = EventForm()
    
    return render(request, 'events/create_event.html', {'form': form})


@login_required
def organizer_dashboard(request):
    hosted_events = Event.objects.filter(organizer=request.user).order_by('-date')
    return render(request, 'events/organizer_dashboard.html', {'hosted_events': hosted_events})

@login_required
def event_manage(request, event_id):
    event = get_object_or_404(Event, id=event_id, organizer=request.user)
    tickets = event.tickets.all().select_related('attendee')
    return render(request, 'events/event_manage.html', {'event': event, 'tickets': tickets})

@login_required
def toggle_checkin(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, event__organizer=request.user)
    ticket.is_checked_in = not ticket.is_checked_in
    ticket.save()
    return redirect('event_manage', event_id=ticket.event.id)


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Automatically log in the user after signup
            return redirect('event_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})




def event_list(request):
    query = request.GET.get('q')
    events = Event.objects.all().order_by('-date')

    if query:
        # Search title, description, or location (Case-insensitive)
        events = events.filter(
            Q(title__icontains=query) | 
            Q(description__icontains=query) | 
            Q(location__icontains=query)
        )

    return render(request, 'events/event_list.html', {'events': events})

@login_required
def checkin_api(request, qr_data):
    if request.method == "POST":
        try:
            # Only the organizer of the event can check people in
            ticket = Ticket.objects.get(qr_code_data=qr_data)
            
            if ticket.event.organizer != request.user:
                return JsonResponse({'status': 'error', 'message': 'Unauthorized'}, status=403)
            
            if ticket.is_checked_in:
                return JsonResponse({'status': 'error', 'message': 'Already Checked In'}, status=400)
            
            ticket.is_checked_in = True
            ticket.save()
            
            return JsonResponse({
                'status': 'success', 
                'attendee': ticket.attendee.username,
                'event': ticket.event.title
            })
        except Ticket.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Invalid Ticket'}, status=404)
            
    return JsonResponse({'status': 'error', 'message': 'Invalid Request'}, status=400)

@login_required
def scanner_view(request, event_id):
    event = get_object_or_404(Event, id=event_id, organizer=request.user)
    return render(request, 'events/scanner.html', {'event': event})