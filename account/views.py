from django.shortcuts import render ,redirect
from django.contrib.auth import login , authenticate , logout
from .forms import LoginForm
from django.contrib.auth.decorators import login_required

def login_views(request):
    
    if request.user.is_authenticated:
        return redirect(
            "redirect_by_role"
        )
    form = LoginForm()
    
    message = ""
    
    if request.method == "POST":
        form = LoginForm(
            request.POST
        )
        
        if form.is_valid():
            
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            
            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user :
                login(
                    request,
                    user
                )
                return redirect("redirect_by_role")
            else :
                message = "Identifiant incorrect"
    
    return render(
        request,
        "account/login.html",
        {
            "form" : form,
            "message" : message
        }
    )
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def redirect_by_role(request):
    
    role = request.user.role
    
    if role == "ADMIN":
        return redirect(
            "dashboard_admin"
        )
    if role == "ACCOUNTANT":
        return redirect(
            "dashboard_accountant"
        )
    if role == "SUPERVISOR":
        return redirect(
            "dashboard_supervisor"
        )
    if role == "TEACHER":
        return redirect(
            "dashboard_teacher"
        )
    if role == "PARENT":
        return redirect(
            "dashboard_parent"
        )
        
    return redirect('login')