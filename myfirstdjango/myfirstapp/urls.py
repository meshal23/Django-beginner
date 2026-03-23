from django.urls import path
from . import views

# define a list of url patterns
urlpatterns = [
    path('', views.index, name="index"), # / -> the page that return by index function
    
    path('form', views.home_view, name='home'),
    path('form/contact', views.contact_view, name='contact'),
    path('form/contact/success',views.contact_success_view, name='contact-success')
]