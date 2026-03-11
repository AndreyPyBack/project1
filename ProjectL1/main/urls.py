from django.urls import path
from .views import CarAPIView, CarDetailView

urlpatterns = [
    path('car-list/', CarAPIView.as_view()),
    path('car/<int:pk>', CarDetailView.as_view())
]
