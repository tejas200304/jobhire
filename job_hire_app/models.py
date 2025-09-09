from django.db import models

# Create your models here.
class login(models.Model):
    username=models.CharField(max_length=200)
    password=models.CharField(max_length=100)
    usertype=models.CharField(max_length=200)

class company(models.Model):
    login=models.ForeignKey(login,on_delete=models.CASCADE)
    company_name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='static/uploads')
    street=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    pincode=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    website=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    

class user(models.Model):
    login=models.ForeignKey(login,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='static/users')
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    street=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    pincode=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    dob=models.CharField(max_length=100)

class qualification(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    education=models.CharField(max_length=100)
    field_of_study=models.CharField(max_length=100)
    institution=models.CharField(max_length=100)
    graduation_year=models.CharField(max_length=100)

class experience(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    duration=models.CharField(max_length=100)
    company_name=models.CharField(max_length=100)
    job_title=models.CharField(max_length=100)

class skill(models.Model):
    skill_name=models.CharField(max_length=100)

class user_skill(models.Model):
    skill=models.ForeignKey(skill,on_delete=models.CASCADE)
    user=models.ForeignKey(user,on_delete=models.CASCADE)

class video_resume(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    video_resume=models.ImageField(upload_to='static/video_resumes')
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    uploaded_date=models.CharField(max_length=100)

class vacancy(models.Model):
    company=models.ForeignKey(company,on_delete=models.CASCADE)
    job_title=models.CharField(max_length=100)
    job_description=models.CharField(max_length=1000)
    required_exp=models.CharField(max_length=1000)
  
    salary=models.CharField(max_length=100)
    date_posted=models.CharField(max_length=100)

class job_skill(models.Model):
    skill=models.ForeignKey(skill,on_delete=models.CASCADE)
    vacancy=models.ForeignKey(vacancy,on_delete=models.CASCADE)

class complaint(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    complaint_text=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)
    status=models.CharField(max_length=100)

class notification(models.Model):
    notification_text=models.CharField(max_length=100)
    date_sent=models.CharField(max_length=100)

class application(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    vacancy=models.ForeignKey(vacancy,on_delete=models.CASCADE)
    date_applied=models.CharField(max_length=100)
    application_status=models.CharField(max_length=100)

class interview(models.Model):
    application=models.ForeignKey(application,on_delete=models.CASCADE)
    interview_date=models.CharField(max_length=100)
    interview_status=models.CharField(max_length=100)
