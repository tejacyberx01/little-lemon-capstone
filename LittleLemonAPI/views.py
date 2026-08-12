from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from restaurant.models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer


class MenuItemsViewSet(viewsets.ModelViewSet):
    """
    GET/POST  /api/menu-items/
    GET/PUT/PATCH/DELETE  /api/menu-items/{id}/

    Read access is open to everyone; creating, updating and deleting a menu
    item requires an authenticated (logged-in / token-carrying) user.
    """
    queryset = Menu.objects.all().order_by('id')
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_fields = ['title']
    search_fields = ['title', 'description']
    ordering_fields = ['price', 'title']


class BookingViewSet(viewsets.ModelViewSet):
    """
    GET/POST  /api/bookings/
    GET/PUT/PATCH/DELETE  /api/bookings/{id}/

    Read access is open to everyone; creating, updating and deleting a
    booking requires an authenticated (logged-in / token-carrying) user.
    """
    queryset = Booking.objects.all().order_by('booking_date')
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_fields = ['name']
    search_fields = ['name']
    ordering_fields = ['booking_date', 'no_of_guests']
