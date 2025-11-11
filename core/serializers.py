from rest_framework import serializers
from .models import Book
class BookSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only = True)
    title = serializers.CharField()
    author = serializers.CharField()
    published_year = serializers.IntegerField()

    def create(self, validated_data):
        return Book.objects.create(**validated_data)