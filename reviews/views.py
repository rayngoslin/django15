from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from .models import Review
from django.contrib.auth.decorators import login_required
from django import forms

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['title', 'content']

def review_list(request):
    reviews = Review.objects.select_related('author').order_by('-pub_date')
    return render(request, 'review_list.html', {'reviews': reviews})

@login_required
def add_review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.author = request.user
            review.save()
            return redirect('review_list')
    else:
        form = ReviewForm()
    return render(request, 'add_review.html', {'form': form})

def index(request):
    reviews = Review.objects.all()
    return render(request, 'index.html', {'reviews': reviews})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})
