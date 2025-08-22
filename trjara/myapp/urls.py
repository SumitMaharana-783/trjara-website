
from django.urls import path
from . import views
from .views import home, about, blogs, contact, privacy, terms, admin, survey, buyer, init_redirect
from .views import blog_01

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('blogs/', blogs, name='blogs'),
    path('privacy/', privacy, name='privacy'),
    path('terms/', terms, name='terms'),
    path('admin/', admin, name='admin'), # Admin Page Memes
    path('init/', init_redirect, name='init-redirect'), #Redirection for login page in amdin panel
    path('survey_form/', survey, name='survey_form'),
    path('buyer_survey/', buyer, name='buyer_survey'),   
    
    # Blogs Files
    path('blog_01/', blog_01, name='blog_01'),   
]