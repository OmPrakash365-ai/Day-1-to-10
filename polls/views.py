# from django.shortcuts import render
# from django.http import HttpResponse

# def index(request):
#     return HttpResponse("Hello, world. You're at the polls index.")

# # Create your views here.

from django.http import HttpResponse
from django.template import loader
from .models import signupUser, users
from .models import LoginUser
from django.contrib import messages

def index(request):
    myusers = users.objects.all().values()
    template = loader.get_template('user_list.html')
    context = {
        'myusers': myusers,
    }
    return HttpResponse(template.render(context, request))


from django.shortcuts import redirect, render 
from .forms import InputForm

def home_view(request):
    context = {}
    context['form'] = InputForm()
    return render(request, "home.html", context)

def form_view(request):
    if request.method == "POST":
        print(request.POST)  #Prints the POSTED data as a QueryDict
        name = request.POST.get('Your_name')
        email = request.POST.get('Your_email')

    return render(request, "form.html")

def title_view(request):
    if request.method == "POST":
        print(request.POST)
        title = request.POST.get('title')

    return render(request, "form.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = None
        #prefer signup user; fall back to legacy LoginUser if present

        try:
            user = signupUser.objects.get(username=username, is_active=True)
        except signupUser.DoesNotExist:
            try:
                user = LoginUser.objects.get(username=username, is_active=True)
            except LoginUser.DoesNotExist:
                user = None
                
        if user and user.check_password(password):
            messages.success(request, f"Welcome back, {username}!")
            return redirect("home")
        
        messages.error(request, "Invalid username or password. Please try again.")

    return render(request, "login.html")



def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not username or not password or not email:
            messages.error(request, "All fields are required.")
        elif signupUser.objects.filter(username=username).exists():
            messages.error(request, "Username already taken. Please choose another.")
        elif signupUser.objects.filter(email=email).exists():
            messages.error(request, "Email already registered. Please use another.")
        else:
            new_user = signupUser(username=username, email=email)
            new_user.set_password(password)
            new_user.save()
            messages.success(request, "Signup successful! You can now log in.")
        return redirect('login')
        
    return render(request, "signup.html")


