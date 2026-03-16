from .models import Post
from django.shortcuts import render,get_object_or_404

# Create your views here.

def blog(request):
    postl = Post.objects.raw("SELECT * FROM posts_post")
    return render(request, 'pages/post/blog.html', {'postl': postl})

def post_detail(request, slug):
    pos = get_object_or_404(Post, slug=slug)
    return render(request, 'pages/post/post_details.html', {'pos': pos})
