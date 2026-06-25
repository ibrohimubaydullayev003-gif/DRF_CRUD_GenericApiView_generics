from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.generics import GenericAPIView

from .models import Book
from .serializer import BookSerializer

def response_model(msg, status, data=None):
    return Response({
        "msg": msg,
        "status": status,
        "data": data
    })

class ListCreate(GenericAPIView):
    serializer_class = BookSerializer
    queryset = Book.objects.all()


    def post(self, request):
        serializer = self.get_serializer(self.get_queryset(), many=True)
        return self.response("Book list", status.HTTP_200_OK, serializer.data)

    def get(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(rasi_exception=True)
        serializer.save()
        return response_model("Book create", status.HTTP_201_CREATED, serializer.data)

class UpdateDeleteDetail(GenericAPIView):
    serializer_class = BookSerializer
    queryset = Book.objects.all()
    def get_object(self, request, pk):
        book = Book.objects.filter(pk=pk).first()
        if not book:
            raise ValidationError({
                'error': 'Book not found',
                'status': status.HTTP_204_NO_CONTENT
            })
        return book
    def get(self, request, pk):
        book = self.get_object(pk)
        serializer = self.get_serializer(book)
        return resopnse_model('Book detial', status.HTTP_200_OK, serializer.data)
    def delete(self, request, pk):
        book = self.get_object(pk)
        book.delete()
        return response_model('Book delete', status.HTTP_204_NO_CONTENT)
    def put(self, request, pk):
        book = self.get_object(pk)
        serializer = self.get_serializer(instance=book, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return resopnse_model('Book put', status.HTTP_200_OK, serializer.data)
    def patch(self, request, pk):
        book = self.get_object(pk)
        serializer = self.get_serializer(instance=book, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return resopnse_model('Book patch', status.HTTP_200_OK, serializer.data)









