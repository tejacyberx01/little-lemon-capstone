from rest_framework import serializers
from restaurant.models import Menu, Booking


class MenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Menu
        fields = ['id', 'title', 'price', 'inventory', 'description']

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError('Price must be greater than 0')
        return value

    def validate_inventory(self, value):
        if value < 0:
            raise serializers.ValidationError('Inventory cannot be negative')
        return value


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'name', 'no_of_guests', 'booking_date', 'comment']

    def validate_no_of_guests(self, value):
        if value <= 0:
            raise serializers.ValidationError('Number of guests must be at least 1')
        return value
