from rest_framework import serializers
from .models import Car, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name_category']


class CarSerializer(serializers.ModelSerializer):
    category = CategorySerializer(many=True)

    class Meta:
        model = Car
        fields = ['name', 'country', 'info', 'category']
