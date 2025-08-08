from django.urls import path
from .views import create_booking, list_bookings, BookingListCreateView

urlpatterns = [
    path('bookings/create/', create_booking, name='create-booking'),
    path('bookings/list', list_bookings),
    path('bookings/', BookingListCreateView.as_view()),
]
