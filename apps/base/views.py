from django.shortcuts import render
from .models import Post

def home(request):
    posts=Post.objects.all()
    return render(request,'pages/home.html',{'posts':posts})

def about(request):
    return render(request,'pages/about.html')

def members(request):
    return render(request,'pages/members.html')

def services(request):
    posts=Post.objects.all()
    return render(request,'pages/services.html',{'posts':posts})

def servic_details(request):
    return render(request,'pages/services_details.html')

def testimonial(request):
    return render(request,'pages/testimonial.html')

def contact(request):
    return render(request,'pages/contact.html')