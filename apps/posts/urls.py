from django.urls import path
from .views import blog, post_detail


urlpatterns = [
    path('Blog/',blog,name='blog'),
    path('Blog/<slug:slug>/', post_detail, name='post_detail'),
]
