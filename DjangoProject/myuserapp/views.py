from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings
import random


# Create your views here.
def homepage(request):
    return render(request,"home.html")
def aboutpage(request):
    return render(request,"about.html")
def contactpage(request):
    return render(request,"contact.html")
def anapage(request):
    return render(request,"a&a.html")

# Create your views here.

def mailsendDjangoProject(request):
    subject = 'Django Mail Demo'
    message = 'Hello there'
    email_from = settings.EMAIL_HOST_USER
    recipient_list = ['kavyavyas0615@gmail.com',]
    send_mail(subject,message,email_from,recipient_list)
    return HttpResponse("Mail Sent")

def contactpageview(request):
    return render(request,"contact.html")

def mailsendprocess(request):
    subject = request.POST['txt2']
    message = request.POST['txt3']
    recipient_list = [request.POST['txt1']]

    email_from = settings.EMAIL_HOST_USER
    

    send_mail(subject, message, email_from, recipient_list)
    return HttpResponse("Thank You For Contacing Us")

def contactpage(request):
    subject = 'OTP'
    email_from = settings.EMAIL_HOST_USER
    otp= random.randint(1111,9999)
    message = 'Your OTP is',otp
    recipient_list = ['kavyavyas0615@gmail.com',]
    send_mail(subject,message,email_from,recipient_list)

def contactpage(request):
    return render(request,"contact.html")


def contactpageprocess(request):
    txt1 = request.POST['txt2']
    txt2 = request.POST['txt2']
    txt3 = request.POST['txt3']

    mymsg = "Hello has Contact you",txt1,"Mobile Number is",txt2,"Message is",txt3
    subject = 'Contact us from Website'
    email_from = settings.EMAIL_HOST_USER
    message = mymsg
    recipient_list = ['kavyavyas0615@gmail.com',]
    send_mail(subject,message,email_from,recipient_list)
    return HttpResponse("Thank You For Contacting Us")

def loginpage(request):
    return render(request,"login.html")

def loginprocess(request):
    txt1 = request.POST['email']
    
    request.session['myemail'] = txt1
    return redirect(dashboard)

def dashboard(request):
    if request.session.has_key('myemail'):
        return render(request,"dashboard.html")
    else:
        return redirect(loginpage)
    
def logout(request):
    del request.session['myemail']
    return redirect(loginpage)


