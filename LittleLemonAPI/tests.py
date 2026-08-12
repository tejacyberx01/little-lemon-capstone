from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from restaurant.models import Menu, Booking


class MenuItemsAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='staff', password='StrongPass123')
        self.menu_item = Menu.objects.create(
            title='Pasta', price=15, inventory=20, description='Creamy pasta'
        )

    def test_list_menu_items_is_public(self):
        response = self.client.get('/api/menu-items/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_menu_item_requires_auth(self):
        response = self.client.post('/api/menu-items/', {
            'title': 'Pizza', 'price': 20, 'inventory': 10, 'description': 'Cheesy'
        })
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_menu_item_authenticated(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/menu-items/', {
            'title': 'Pizza', 'price': 20, 'inventory': 10, 'description': 'Cheesy'
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Menu.objects.count(), 2)

    def test_reject_negative_price(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/menu-items/', {
            'title': 'Bad Item', 'price': -5, 'inventory': 10
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class BookingAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='staff2', password='StrongPass123')
        self.booking = Booking.objects.create(
            name='Alice', no_of_guests=3, booking_date='2026-08-25T19:00:00Z'
        )

    def test_list_bookings_is_public(self):
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_booking_requires_auth(self):
        response = self.client.post('/api/bookings/', {
            'name': 'Bob', 'no_of_guests': 2, 'booking_date': '2026-08-26T19:00:00Z'
        })
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_booking_authenticated(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/bookings/', {
            'name': 'Bob', 'no_of_guests': 2, 'booking_date': '2026-08-26T19:00:00Z'
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 2)

    def test_delete_booking_authenticated(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(f'/api/bookings/{self.booking.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class RegistrationAndTokenAuthTest(APITestCase):
    def test_user_registration(self):
        response = self.client.post('/auth/users/', {
            'username': 'newuser', 'password': 'StrongPass123'
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_token_login(self):
        User.objects.create_user(username='tokenuser', password='StrongPass123')
        response = self.client.post('/auth/token/login/', {
            'username': 'tokenuser', 'password': 'StrongPass123'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('auth_token', response.data)
