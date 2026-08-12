from django.db import models


class Menu(models.Model):
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True, default='')

    def __str__(self):
        return f'{self.title} : {self.price:.2f}'


class Booking(models.Model):
    name = models.CharField(max_length=255)
    no_of_guests = models.PositiveIntegerField()
    booking_date = models.DateTimeField()
    comment = models.TextField(blank=True, default='')

    class Meta:
        ordering = ['booking_date']

    def __str__(self):
        return f'{self.name} - {self.booking_date}'
