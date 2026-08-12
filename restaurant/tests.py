from django.test import TestCase
from django.urls import reverse
from .models import Menu, Booking


class MenuModelTest(TestCase):
    def test_menu_str(self):
        item = Menu.objects.create(title='IceCream', price=80, inventory=100)
        self.assertEqual(str(item), 'IceCream : 80.00')


class BookingModelTest(TestCase):
    def test_booking_str(self):
        booking = Booking.objects.create(
            name='John Doe', no_of_guests=4, booking_date='2026-08-20T19:00:00Z'
        )
        self.assertIn('John Doe', str(booking))


class RestaurantViewsTest(TestCase):
    def setUp(self):
        Menu.objects.create(title='Greek Salad', price=12, inventory=50, description='Fresh salad')

    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Little Lemon')

    def test_about_page(self):
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)

    def test_menu_page_lists_items(self):
        response = self.client.get(reverse('menu'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Greek Salad')

    def test_book_page_get(self):
        response = self.client.get(reverse('book'))
        self.assertEqual(response.status_code, 200)

    def test_book_page_post_creates_booking(self):
        response = self.client.post(reverse('book'), {
            'name': 'Jane Doe',
            'no_of_guests': 2,
            'booking_date': '2026-09-01T18:30',
            'comment': 'Window seat please',
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Booking.objects.count(), 1)
