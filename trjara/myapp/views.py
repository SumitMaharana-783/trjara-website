from django.shortcuts import render, redirect

def home(request):
    return render(request, 'pages/home.html')

def about(request):
    return render(request, 'pages/about.html')

def contact(request):
    return render(request, 'pages/contact.html')

def blogs(request):
    return render(request, 'pages/blogs.html')

def privacy(request):
    return render(request, 'pages/privacy.html')

def terms(request):
    return render(request, 'pages/terms.html')

def admin(request):
    return render(request, 'pages/admin.html')

#Redirection View for Admin Login Page
def init_redirect(request):
    if request.user.is_authenticated and request.user.is_superuser:
        return redirect('/admin/admin_dashboard')
    return redirect('/admin/login')

def survey(request):
    return render(request, 'base/survey_form.html')

def buyer(request):
    return render(request, 'base/buyer_survey.html')

# Blog Files
def blog_01(request):
    return render(request, "blogs/blog_01.html") 
