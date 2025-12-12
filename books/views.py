from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import Book, BorrowRecord
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/book_list.html', {'books': books})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/book_detail.html', {'book': book})

@login_required
def borrow_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    
    if book.available_copies <= 0:
        messages.error(request, 'This book is not available.')
        return redirect('book_detail', pk=pk)
    
    # Check if user already has this book
    existing = BorrowRecord.objects.filter(
        book=book, 
        borrower=request.user, 
        status='borrowed'
    ).exists()
    
    if existing:
        messages.error(request, 'You have already borrowed this book.')
        return redirect('book_detail', pk=pk)
    
    # Create borrow record
    due_date = timezone.now().date() + timedelta(days=14)
    BorrowRecord.objects.create(
        book=book,
        borrower=request.user,
        due_date=due_date
    )
    
    # Update available copies
    book.available_copies -= 1
    book.save()
    
    messages.success(request, f'Successfully borrowed "{book.title}". Due date: {due_date}')
    return redirect('my_borrowed_books')

@login_required
def return_book(request, pk):
    borrow_record = get_object_or_404(
        BorrowRecord, 
        pk=pk, 
        borrower=request.user, 
        status='borrowed'
    )
    
    # Update record
    borrow_record.status = 'returned'
    borrow_record.return_date = timezone.now()
    borrow_record.save()
    
    # Update available copies
    book = borrow_record.book
    book.available_copies += 1
    book.save()
    
    messages.success(request, f'Successfully returned "{book.title}".')
    return redirect('my_borrowed_books')

@login_required
def my_borrowed_books(request):
    borrowed = BorrowRecord.objects.filter(
        borrower=request.user, 
        status='borrowed'
    )
    history = BorrowRecord.objects.filter(
        borrower=request.user, 
        status='returned'
    )[:10]
    
    return render(request, 'books/my_books.html', {
        'borrowed': borrowed,
        'history': history
    })

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Auto-login after registration
            messages.success(request, 'Account created successfully! Welcome to the library.')
            return redirect('book_list')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form})