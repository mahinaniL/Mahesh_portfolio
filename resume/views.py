from django.shortcuts import render,redirect
from .forms import ResumeUploadForm
from .models import Resume
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Project
from .models import Experience 
from django.conf import settings
from .models import Contact
from django.http import HttpResponse

# from django.core.mail import send_mail  # this is contact form send message to the original emial whose send a msg  to me usin onta form
# from django.contrib import messages  # this is contact form send message to the original emial whose send a msg  to me usin onta form

def home(request):
    return render(request, "home.html")

def about(request):
    return render(request,"about.html")

def projects(request):
    return render(request,"projects.html")

def experience(request):
    return render(request, 'experience.html')  # Make sure this template exists

# def experience_static_view(request):  # ✅ new name
#     return render(request,"experience.html")

# def Contact(request):
#     return render(request,"Contact.html")

def themes(request):
    return render(request,"themes.html")
    
def about_view(request):
    skills = ["Python", "HTML", "CSS", "JavaScript", "Angular", "Flask", "Django", "SQLite3", "MySQL", "AI & ML"]
    return render(request, 'about.html', {'skills': skills})


def resume_view(request):
    resume = Resume.objects.last()
    return render(request, 'resume.html', {'resume': resume})

@login_required
def upload_resume(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Only admin can upload resumes.")

    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            Resume.objects.all().delete()  # Optional: keep only latest
            form.save()
            return redirect('resume')
    else:
        form = ResumeUploadForm()
    return render(request, 'upload_resume.html', {'form': form})


    # this is experence in admin side

def project_page(request):
    projects = Project.objects.order_by('-date_added')
    return render(request, 'projects.html', {'projects': projects})

def experience_view(request):
    experiences = Experience.objects.all().order_by('-id')
    return render(request, 'experience.html', {'experiences': experiences})


# this is contact form when the user send me a mesage using contact form i get original msg 


# def contact_view(request):
#     if request.method == 'POST':
#         name = request.POST.get('name')
#         email = request.POST.get('email')
#         message = request.POST.get('message')

#         subject = f"New Contact Message from {name}"
#         body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"

#         try:
#             send_mail(
#                 subject,
#                 body,
#                 'your_gmail@gmail.com',  # FROM
#                 ['your_gmail@gmail.com'],  # TO (your email)
#                 fail_silently=False,
#             )
#             messages.success(request, "Message sent successfully!")
#         except Exception as e:
#             messages.error(request, f"Error: {e}")

#         return redirect('/Contact/')  # or wherever your contact page is

#     return render(request, 'contact.html')


# this is contact  formin live user send_mail to me

def contact(request):
    if request.method=="POST":
        contact=Contact()
        name=request.POST.get('name')
        email=request.POST.get('email')
        message=request.POST.get('message')
        contact.name=name
        contact.email=email
        contact.message=message
        contact.save()
        return render(request, 'contact_success.html')

    return render(request,'contact.html')
    