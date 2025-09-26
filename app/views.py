
from django.shortcuts import render
from django.http import HttpResponse

books = [
    {"title": "html", "author": "martin"},
    {"title": "python", "author": "monty"},
]

def profile_view(request, name, year):
    return HttpResponse("year and name")

def book_list_view(request):
    return HttpResponse(books)

def book_detail_view(request, title):
        book = next(item for item in books if item["title"].lower() == title.lower())
        response_text = f"<h1>Book Details: {book['title']}</h1><p>Author: {book['author']}</p>"
        return HttpResponse(response_text)

def cause_error_view(request):
    return HttpResponse(f"Result: not divide with zero")

def custom_404_view(request, exception):
    return HttpResponse("The requested page could not be found", status=404)

def custom_500_view(request):
    return HttpResponse("500 Internal Server error ,Something went wrong on the server.", status=500)
