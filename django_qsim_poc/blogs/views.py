from django.shortcuts import render
from django.http import HttpResponse
from .models import Post
from django.db.models import Q

def home(request):
    posts = Post.objects.all()
    
    # Get filter parameters
    title_filter = request.GET.get('title', '')
    content_filter = request.GET.get('content', '')
    author_filter = request.GET.get('author', '')
    
    # Apply filters
    if title_filter:
        posts = posts.filter(title__icontains=title_filter)
    if content_filter:
        posts = posts.filter(content__icontains=content_filter)
    if author_filter:
        posts = posts.filter(authors__username__icontains=author_filter)
    
    context = {
        'posts': posts,
        'title_filter': title_filter,
        'content_filter': content_filter,
        'author_filter': author_filter,
    }
    return render(request=request, template_name='blog/home.html', context=context)

def about(request):
    return render(request=request, template_name='blog/about.html')
# Create your views here.
