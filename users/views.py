from django.shortcuts import render

# Create your views here.

def LoginView(request):
    return render(request, 'users/login.html')

def RegisterView(request):
    return render(request, 'users/register.html')

def LogoutView(request):
    return render(request, 'users/logout.html')

def ProfileView(request):
    return render(request, 'users/profile.html')

def EditProfileView(request):
    return render(request, 'users/edit_profile.html')

def ChangePasswordView(request):
    return render(request, 'users/change_password.html')