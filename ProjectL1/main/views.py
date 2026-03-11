from rest_framework import generics
from .models import Car
from .serializers import CarSerializer


# Create your views here.
class CarAPIView(generics.ListCreateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

class CarDetailView(generics.RetrieveAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer