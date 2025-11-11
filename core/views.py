from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework.decorators import api_view
from .serializers import BookSerializer
from .models import Book
from rest_framework.views import APIView
from rest_framework import status

@api_view(['GET', 'POST'])
def book(request: Request):
    if request.method == 'GET':
        query = request.query_params.get('author')
        if query:
            books = Book.objects.filter(author__contains=query)
            serializer = BookSerializer(books, many=True)
            return Response(serializer.data)
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)
    
    else:
        serializer = BookSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
  "message": "Kitob muvaffaqiyatli qo‘shildi",
  "book":{"id":serializer.data['id'], "title":serializer.data['title'], "author": serializer.data['author'], "published_year": serializer.data['published_year']}
}
)
        else:
             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])       
def get_book(request: Request, author):
    try:
          print('Ishlayabdi get')
          book = Book.objects.get(author__contains=author)
    except:
         return Response({'javob': "topilmadi!"})
    if book:
         serializer = BookSerializer(book)
         return Response(serializer.data)
    
        

class BookView(APIView):
    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)
    
    def post(self, request):
            serializer = BookSerializer(data = request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
  "message": "Kitob muvaffaqiyatli qo‘shildi",
  "book":{"id":serializer.data['id'], "title":serializer.data['title'], "author": serializer.data['author'], "published_year": serializer.data['published_year']}
})
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



