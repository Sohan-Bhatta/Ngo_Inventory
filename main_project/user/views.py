from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from .models import CustomUser



def signup(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            print("✅ Saved user:", user.username, user.role, user.address)
            login(request, user)  # or wherever you want

            if user.role == CustomUser.Role.DONOR:
                return redirect('donor_page')
            elif user.role == CustomUser.Role.VOLUNTREE:
                return redirect('voluntree_page')
            else:
                return redirect('home_page')


        else:
            print("❌ Errors:", form.errors)
    else:
        form = CustomUserCreationForm()
    
    return render(request, "user/signup.html", {"form": form})

def login_page(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            # return redirect('home')  # Redirect after login
            if user.role == CustomUser.Role.DONOR:
                return redirect('donor_page')
            elif user.role == CustomUser.Role.VOLUNTREE:
                return redirect('voluntree_page')
            else:
                return redirect('home_page')
    else:
        initial_data = {'username':'', 'password':'', }
        form = AuthenticationForm(initial = initial_data)
    return render(request, 'user/login.html', {'form': form})

