from rest_framework.routers import DefaultRouter
from .views import MenuItemsViewSet, BookingViewSet

router = DefaultRouter()
router.register('menu-items', MenuItemsViewSet, basename='menu-items')
router.register('bookings', BookingViewSet, basename='bookings')

urlpatterns = router.urls
