from django.db import models

# Create your models here.

class Resume(models.Model):
    uploaded_at = models.DateTimeField(auto_now=True)
    pdf_file = models.FileField(upload_to='resumes/')

    def __str__(self):
        return f"Resume uploaded on {self.uploaded_at}"


# # this is resume uploading in admin side 

# class Experience(models.Model):
#     title = models.CharField(max_length=200)
#     company = models.CharField(max_length=200)
#     location = models.CharField(max_length=100)
#     start_date = models.CharField(max_length=50)
#     end_date = models.CharField(max_length=50)
#     description = models.TextField()
#     image = models.ImageField(upload_to='experience_images/')

#     def __str__(self):
#         return self.title

# class Project(models.Model):
#     name = models.CharField(max_length=200)
#     description = models.TextField()
#     modal_title = models.CharField(max_length=200)
#     modal_description = models.TextField()
#     image = models.ImageField(upload_to='project_images/')

#     def __str__(self):
#         return self.name



class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    link = models.URLField(blank=True, null=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
class Experience(models.Model):
    position = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField(blank=False)
    image = models.ImageField(upload_to='experience_images/', blank=True)  # optional if you're using images

    def __str__(self):
        return f"{self.position} at {self.company}"

# this is contact form
class Contact(models.Model):
    name=models.CharField(max_length=200)
    email=models.EmailField()
    message=models.TextField()
    
    def __str__(self):

        return self.name