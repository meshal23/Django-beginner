from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required # add logging, access control without changing original function code so they are immediately involved, trigger other functions
#For class based views [CBV]
from django.contrib.auth.mixins import LoginRequiredMixin # mixins are reuseable classes that can add specific functionalities to class based views without beings primary parent class (LoginRequiredMixin -> verify that the current user is authenticated)
# For class based Views [CBV]
from django.views import View
#Import User class
from django.contrib.auth.models import User
#Import the RegisterForm from forms.py
from .forms import RegisterForm

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")

            # create new user
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'accounts/register.html', {'form': form})  # ✅ Return for invalid form
    else:
        form = RegisterForm()
        return render(request, 'accounts/register.html', {'form':form})

def login_view(request):
    error_message = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # authenticate the user
        user = authenticate(request, username=username, password=password)
        print(user)

        if user is not None:
            login(request, user)
            next_url = request.POST.get('next') or request.GET.get('next') or 'home'
            return redirect(next_url)
        else:
            error_message = "Invalid Credentials"
    return render(request, 'accounts/login.html', {'error':error_message })


def logout_view(request):
    if request.method == "POST":
        logout(request) #remove the authenticated user's id from the request & flush their session data
        return redirect('login')
    else:
        return redirect('home')



# Home View
# Using decorator
#   Purpose : Require login for this Home View 
@login_required
def home_view(request):
    return render(request, 'auth1_app/home.html')

# Protected View (CBV)
# Purpose : protected view is going to mimic any protected area only restricted for logged in users 
# anyone who is not registered or logged in cannot see the content of this protected page

class ProtectedView(LoginRequiredMixin, View):
    # for protect a page we need 2 things 
    # 1. login url
    # 2. redirect url (by default we put next)
    login_url = '/login/'
    redirect_field_name = 'redirect_to'

    # logic part - defining protected area so only logged in users can access
    def get(self, request):
        return render(request, 'registration/protected.html')






# --------------------------------------------#
# extra things #
# mixins - is a class that provides specific behaviors to other classes through inheritance