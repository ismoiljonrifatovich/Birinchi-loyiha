from django.urls import path
from .views import home,about, members,services,servic_details,testimonial,contact

urlpatterns = [
    path('',home, name='home'),
    path('About/',about,name='about'),
    path('Members/',members,name='members'),
    path('Services/',services,name='services'),
    path('Services_details/',servic_details,name='services-details'),
    path('Testimonial',testimonial,name='testimonial'),
    path('Contact/',contact,name='contact')

]
