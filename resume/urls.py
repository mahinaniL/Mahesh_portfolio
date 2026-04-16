
from django.urls import path 
from .import views 


urlpatterns = [                             
    path("",views.home,name="home"),
    path("about/",views.about,name="about"),
    path('projects/', views.project_page, name='projects'),
    path('experience/', views.experience_view, name='Experience'),  # <-- ADD THIS LINE
    path("Contact/",views.contact,name="Contact"),
    path("themes/",views.themes,name="themes"),
    path('resume/', views.resume_view, name='resume'),
    path('upload-resume/', views.upload_resume, name='upload_resume'),

    
]
