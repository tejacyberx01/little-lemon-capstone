from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Menu, Booking
from .forms import BookingForm


def home(request):
    featured = Menu.objects.all()[:6]
    return render(request, 'restaurant/index.html', {'featured': featured})


def about(request):
    return render(request, 'restaurant/about.html')


def menu(request):
    menu_items = Menu.objects.all()
    return render(request, 'restaurant/menu.html', {'menu_items': menu_items})


def menu_item(request, pk):
    item = Menu.objects.get(pk=pk)
    return render(request, 'restaurant/menu_item.html', {'item': item})


def book(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your table has been booked!')
            return redirect('book')
    else:
        form = BookingForm()
    bookings = Booking.objects.all()
    return render(request, 'restaurant/book.html', {'form': form, 'bookings': bookings})
