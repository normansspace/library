from django.shortcuts import render

# Create your views here.
def about(request):
    return render(request, 'add_books/about')
def book_details(request):
    return render(request, 'add_books/book_details')
def book_list(request):
    return render(request, 'add_books/book_list')
def contact(request):
    return render(request, 'add_books/contact')