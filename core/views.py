from django.shortcuts import render, get_object_or_404
from .models import Barber, Service, ContactMessage
from .forms import AppointmentForm, ContactForm

# Home
def home(request):
    return render(request, 'core/home.html')

# Services
def services(request):
    services = Service.objects.all()
    return render(request, 'core/services.html', {'services': services})

# Barbers list
def barbers(request):
    barbers = Barber.objects.all()
    return render(request, 'core/barbers.html', {'barbers': barbers})

# Booking
def book(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'core/appointment_success.html')
    else:
        form = AppointmentForm()

    return render(request, 'core/book.html', {'form': form})

# Barber detail + gallery
def barber_detail(request, barber_id):
    barber = get_object_or_404(Barber, id=barber_id)
    return render(request, 'core/barber_detail.html', {'barber': barber})

# Contact form (saves messages)
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            ContactMessage.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                message=form.cleaned_data['message']
            )
            return render(request, 'core/contact_success.html')
    else:
        form = ContactForm()

    return render(request, 'core/contact.html', {'form': form})