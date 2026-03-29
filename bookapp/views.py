from django.shortcuts import render, redirect
from .models import Book

def addBookView(request):
    if request.method == "POST":
        name = request.POST.get('name')
        author = request.POST.get('author')
        price = request.POST.get('price')

        book = Book
        book.name = name
        book.author = author
        book.price = price 
        book.save()

        return redirect("/books")
    
    else:
        return render(request, 'bookform.html')
    
def bookList(request):
    books = Book.objects.all()
    return render(request, "booklist.html", {"books":books})


def updateBook(request, book_id):
    book = Book.objects.get(id=book_id)

    if request.method == "POST":
        book.name = request.POST.get("name")
        book.author = request.POST.get("author")
        book.price = request.POST.get("price")
        book.save()

        return redirect("/books")
    
    return render(request, "updatebook.html", {"book":book})

def deleteBook(request, book_id):
    book = Book.objects.get(id=book_id)
    book.delete()
    return redirect("/books")