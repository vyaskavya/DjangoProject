from .import views
from django.urls import path
urlpatterns =[
    path('',views.homepage),
    path('home',views.homepage),
    path('about',views.aboutpage),
    path('contact',views.contactpage),
    path('a&a',views.anapage),
    
    path('contact',views.contactpageview,name='contact'),
    path('process',views.mailsendprocess,name='contact'),
    path('login',views.loginpage),
    path('loginprocess',views.loginprocess),
    path('dashboard',views.dashboard),
    path('logout',views.logout)

    
    ]