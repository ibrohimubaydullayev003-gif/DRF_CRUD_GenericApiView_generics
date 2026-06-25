from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = "__all__"

        def validate_price(self, value):
            if value < 0:
                raise ValidationError({"error": "narx 0 dan katta bo'lishi kerak"})
            return value