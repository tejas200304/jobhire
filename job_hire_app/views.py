
# Create your views here.
from django.shortcuts import render,redirect
from django.http import HttpResponse, JsonResponse
from job_hire_app.models import *
import datetime
# from django.core.serializers import serialize



# # Create your views here.
def public_home(request):
    return render(request,'public_pages/public_home.html')

def logins(request):
    if 'sub' in request.POST:
        uname=request.POST['uname']
        psw=request.POST['psw']

        try:


            qa=login.objects.get(username=uname,password=psw)
            if qa:

                request.session['lid']=qa.pk
                

                if qa.usertype=='admin':
                     return HttpResponse("""
    <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); color: white; padding: 20px; text-align: center; border-radius: 20px;">
        <img src="/static/assets/img/loading.gif" alt="Smiley Image" style="width: 200px; height: 300px;border-radius: 20px;">
       
    </div>
    <script>
        setTimeout(function() {
            window.location.href ='admin_home';
        }, 4000); // Redirect after 2 seconds
    </script>
"""   )
                

                
                elif qa.usertype=='user':
                     qu=user.objects.get(login_id=request.session['lid'])

                     if qu:
                          
                          request.session['uid']=qu.pk 
                          return HttpResponse("""
    <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); color: white; padding: 20px; text-align: center; border-radius: 20px;">
        <img src="/static/assets/img/loading.gif" alt="Smiley Image" style="width: 200px; height: 300px;border-radius: 20px;">
    
    </div>
    <script>
        setTimeout(function() {
            window.location.href ='user_home';
        }, 4000); // Redirect after 2 seconds
    </script>
"""   ) 

                elif qa.usertype=='company':
                     qs=company.objects.get(login_id=request.session['lid'])

                     if qs:
                         request.session['cid']=qs.pk
                         return HttpResponse("""
    <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); color: white; padding: 20px; text-align: center; border-radius: 20px;">
        <img src="/static/assets/img/loading.gif" alt="Smiley Image" style="width: 200px; height: 300px;border-radius: 20px;">
    </div>
    <script>
        setTimeout(function() {
            window.location.href ='/cmpny_home';
        }, 4000); // Redirect after 2 seconds
    </script>
"""   )


                       

        except:
            return HttpResponse("<script>alert('Invalid Cridentials');window.location='/login'</script>") 

                
                
    return render(request,'public_pages/login.html')


#   ADMIN   ##########################################################################################################################


def admin_home(request):
    return render(request,'admin_pages/admin_home.html')

#----------------------------------------------------------------------#

def admin_approve_cmpny(request):
    q1=company.objects.all()
    return render(request,'admin_pages/admin_approve_cmpny.html',{'q1':q1})


def cmpny_accept(request,id):
    q2=company.objects.get(id=id)
    q2.status='Approved'
    q2.save()
    logid=q2.login_id
    f=login.objects.get(id=logid)
    f.usertype='company'
    f.save()

    return HttpResponse("<script>alert('Approved......');window.location='/admin_approve_cmpny'</script>") 

def  cmpny_reject(request,id):
    q3=company.objects.get(id=id)
    q3.status='Rejected'
    q3.save()
    return HttpResponse("<script>alert('Rejected......');window.location='/admin_approve_cmpny'</script>") 


#---------------------------------------------------------------------------------------------#

def admin_view_users(request):
    q1=user.objects.all()
    return render(request,'admin_pages/admin_view_users.html',{'q1':q1})


#---------------------------------------------------------------------------------------------#

def admin_view_vacancy(request):
    q1=vacancy.objects.all()
    return render(request,'admin_pages/admin_view_vacancy.html',{'q1':q1})

#--------------------------------------------------------------------------------------#


def admin_skill_management(request):
         
         q1=skill.objects.all()
         if 'sub' in request.POST:
            skill_name=request.POST['skill_name']
            q1=skill(skill_name=skill_name)
            q1.save()
            return HttpResponse("""
                        <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);  color: white; padding: 20px; text-align: center; border-radius: 20px;">
                        <img src="/static/assets/img/success.gif" alt="Smiley Image" style="width: 100px; height: 100px;border-radius: 20px;">
                        <h3 style="color:green;">Successfully added </h3>
                        </div>
                        <script>
            setTimeout(function() {
                window.location.href = '/admin_skill_management';
            }, 2000); // Redirect after 2 seconds
           </script>""")
         
         return render(request,'admin_pages/admin_skill_management.html',{'q1':q1})


def skill_del(request,id):
    q3=skill.objects.get(id=id)
    q3.delete()
    return HttpResponse("""
                        <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);  color: white; padding: 20px; text-align: center; border-radius: 20px;">
                        <img src="/static/assets/img/delete.gif" alt="Smiley Image" style="width: 100px; height: 100px;border-radius: 20px;">
                        <h3 style="color:red;"> Deleted.... </h3>
                        </div>
                        <script>
            setTimeout(function() {
                window.location.href = '/admin_skill_management';
            }, 2000); // Redirect after 2 seconds
           </script>""")
    

def skill_upd(request,id):
    q6=skill.objects.get(id=id)
    if 'update' in request.POST:
        skill_name=request.POST['skill_name']
        q6.skill_name=skill_name
        q6.save()
        return HttpResponse("""
                        <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);  color: white; padding: 20px; text-align: center; border-radius: 20px;">
                        <img src="/static/assets/img/success.gif" alt="Smiley Image" style="width: 100px; height: 100px;border-radius: 20px;">
                        <h3 style="color:blue;"> Successfully Updated.... </h3>
                        </div>
                        <script>
            setTimeout(function() {
                window.location.href = '/admin_skill_management';
            }, 2000); // Redirect after 2 seconds
           </script>""")
       

    return render(request,'admin_pages/admin_skill_management.html',{'q6':q6})



#------------------------------------------------------------------------------------------#
def admin_view_complaints(request):
    q1=complaint.objects.all()
    return render(request,'admin_pages/admin_view_complaints.html',{'q1':q1})

def admin_reply(request,id):
    q2=complaint.objects.get(id=id)
    if 'sub' in request.POST:
        reply=request.POST['reply']
        q2.reply=reply
        q2.status='replied'
        q2.save()

      
        return HttpResponse("<script>alert('Replied');window.location='/admin_view_complaints'</script>")

    
    return render(request,'admin_pages/admin_reply.html')
#---------------------------------------------------------------------------------------------#

def admin_send_notification(request):
    q1=company.objects.all()
    q2=user.objects.all()
    print(q2,'hhhhhhhhhhhhhhhh')
    date_time=datetime.datetime.now()
    if 'sub' in request.POST:
        noti=request.POST['noti']
        
        q3=notification(notification_text=noti,date_sent=date_time)
        q3.save()
        return HttpResponse("<script>alert('Notification sent...');window.location='/admin_send_notification'</script>")
    return render(request,'admin_pages/admin_send_notification.html',{'q1':q1,'q2':q2})


#    USER  #####################################################################################################################

def user_home(request):
    return render(request,'user_pages/user_home.html')

#------------------------------------------------------------------------------#




#-----------------------------------------------------------------------------------------------------#


def user_upd_skill(request):
    q1 = skill.objects.all()
    q3 = user_skill.objects.filter(user_id=request.session['uid'])

    if 'sub' in request.POST:
        skill_id = request.POST.get('skill')

        # Check if the selected skill is 'other'
        if skill_id == 'other':
            # Get the 'other_skill' value from the form
            other_skill_name = request.POST.get('other_skill')

            # Check if the skill with the given name already exists
            existing_skill = skill.objects.filter(skill_name=other_skill_name).first()

            # If it doesn't exist, create a new skill
            if not existing_skill:
                new_skill = skill(skill_name=other_skill_name)
                new_skill.save()
                skill_id = new_skill.id
            else:
                # Use the ID of the existing skill
                skill_id = existing_skill.id

        # Check if the user already has the selected skill
        existing_user_skill = user_skill.objects.filter(user_id=request.session['uid'], skill_id=skill_id).first()

        # If not, create a new user_skill record
        if not existing_user_skill:
            q2 = user_skill(skill_id=skill_id, user_id=request.session['uid'])
            q2.save()

        return redirect(user_upd_skill)

    return render(request, 'user_pages/user_upd_skill.html', {'q1': q1, 'q3': q3})



def del_skl(request,id):
    q4=user_skill.objects.get(id=id)
    q4.delete()
    return redirect(user_upd_skill)
   
#  COMPANY ########################################################################################################################
def cmp_change_psw(request):
    s=company.objects.get(id=request.session['cid'])
    lid=s.login_id
    l=login.objects.get(id=lid)
    ops=l.password
    if 'submit' in request.POST:
        op=request.POST['op']
        np=request.POST['np']
        cp=request.POST['cp']
        if op == ops and np==cp:
            l.password=np
            l.save()
            return HttpResponse("<script>alert('changed...');window.location.href='/cmpny_home'</script>")
        elif(np!=cp):   
            return HttpResponse("<script>alert('Not Matching...');window.location.href='/cmpny_home'</script>")

            
        else:
            return HttpResponse("<script>alert('Incorrect Password...');window.location.href='/cmpny_home'</script>")
    return render(request,'company_pages/cmp_change_psw.html')


def cmpny_home(request):
    current_date = datetime.datetime.now()
    q2 = interview.objects.all()

    # for i in q2:
    #     interview_date = datetime.datetime.strptime(i.interview_date, '%Y-%m-%dT%H:%M')
    #     if current_date > interview_date:
    #         i.interview_status = 'Canceled'
    #         i.save()
    return render(request,'company_pages/cmpny_home.html')

#-----------------------------------------------------------------------------------------#
def cmpny_reg(request):
        if 'sub' in request.POST:
            img=request.FILES['img']
            cname=request.POST['cname']

            street=request.POST['street']
            city=request.POST['city']
            state=request.POST['state']
            dis=request.POST['dis']
            pin=request.POST['pin']
            phn=request.POST['phn']
            email=request.POST['email']
            web=request.POST['web']
            uname=request.POST['uname']
            psw=request.POST['psw']
            em=company.objects.all()
            print(em)
            for i in em:
                if i.email==email or i.login.username == uname  :
                    return HttpResponse("<script>alert('Invalid UserName or Email...');window.location='/cmpny_reg'</script>")
                else:
                    ql=login(username=uname,password=psw,usertype='pending')
                    ql.save()
                    qt=company(image=img,company_name=cname,street=street,city=city,state=state,district=dis,pincode=pin,phone=phn,email=email,website=web,status='pending',login_id=ql.pk)
                    qt.save()
                    return HttpResponse("<script>alert('registered...');window.location='/cmpny_reg'</script>")
        return render(request,'company_pages/cmpny_reg.html')




#-----------------------------------------------------------------------------------------------------------------------#

def cmpny_mng_vac(request):
    q1=skill.objects.all()
    q2=vacancy.objects.filter(company_id=request.session['cid'])

    date_time = datetime.datetime.now()
    date_only = date_time.date()
    if 'sub' in request.POST:
        job=request.POST['job']
        des=request.POST['des']
        required_skills= request.POST.getlist('required_skills')
        experiences=request.POST['experiences']
        salary=request.POST['salary']
        job=request.POST['job']
        
        q10=vacancy(job_title=job,job_description=des,required_exp=experiences,salary=salary,date_posted=date_only,company_id=request.session['cid'])
        q10.save()

        for i in required_skills:
            q11=job_skill(skill_id=i,vacancy_id=q10.id)
            q11.save()
            return HttpResponse("<script>alert('Added Job Vacancy...');window.location='/cmpny_mng_vac'</script>")


    return render(request,'company_pages/cmpny_mng_vac.html',{'q1':q1,'q2':q2})

def cmpny_upd(request,id): 
    q3=vacancy.objects.get(id=id)
    q13=skill.objects.all()
    q12=job_skill.objects.filter(vacancy_id=id)
      # Get the list of selected skill IDs
    selected_skills = [skill.skill_id for skill in q12]
    
    if 'update' in request.POST:
        job=request.POST['job']
        des=request.POST['des']
        required_skills=request.POST.getlist('required_skills')
        experiences=request.POST['experiences']
        salary=request.POST['salary']
        job=request.POST['job']
        q3.job_title    =job
        q3.job_description=des
        
        q3.required_exp=experiences
        q3.salary=salary
        q3.save()
        # q12=job_skill.objects.filter(vacancy_id=id)
        q12.delete()
                # Add new skills
        for skill_id in required_skills:
            q11 = job_skill(skill_id=skill_id, vacancy_id=id)
            q11.save()    
             # Update the list of selected skills
        selected_skills = required_skills

        return HttpResponse("<script>alert('Updated...');window.location='/cmpny_mng_vac'</script>")
    return render(request,'company_pages/cmpny_mng_vac.html',{'q3':q3,'q13':q13,'selected_skills': selected_skills})

def cmpny_del(request,id):
     q4=vacancy.objects.get(id=id)
     q4.delete()
     return HttpResponse("<script>alert('Deleted...');window.location='/cmpny_mng_vac'</script>")



#----------------------------------------------------------------------------------------------#

def cmpny_view_request(request):
    # q1=vacancy.objects.filter(company_id=request.session['cid'])
    # vac_id=q1.id
    # q2=application.objects.filter(vacancy_id=vac_id)

        # Get the list of vacancies for the company
    q1 = vacancy.objects.filter(company_id=request.session['cid'])

    # Extract vacancy IDs from the queryset
    vacancy_ids = [vacancy.id for vacancy in q1]

    # Filter applications based on the vacancy IDs
    q2 = application.objects.filter(vacancy__id__in=vacancy_ids)


    return render(request,'company_pages/cmpny_view_request.html',{'q2':q2})

#---------------------------------------------------------------------------------------------#

def cmpny_view_profile(request,ap_id,u_id):
    q1=user.objects.filter(id=u_id)
    q2=application.objects.get(id=ap_id)
    q3=user_skill.objects.filter(user_id=u_id)
    q4=experience.objects.filter(user_id=u_id)
    q5=qualification.objects.filter(user_id=u_id)
    if q2.application_status!='Shortlisted':
        q2.application_status='Profile Viewed'
        q2.save()
        

    return render(request,'company_pages/cmpny_view_profile.html',{'q1':q1,'q3':q3,'q4':q4,'q5':q5})
    


def short_list(request,id):
    q6=application.objects.get(id=id)          
    q6.application_status='Shortlisted'
    q6.save()
    return HttpResponse("<script>alert('Short Listed...');window.location='/cmpny_view_request'</script>")


def reject_req(request,id):
    q6=application.objects.get(id=id)          
    q6.application_status='Rejected'
    q6.save()
    return HttpResponse("<script>alert('Rejected...');window.location='/cmpny_view_request'</script>")
#----------------------------------------------------------------------------------------#

def cmpny_view_video_resume(request,u_id):
    q1=video_resume.objects.filter(user_id=u_id)
    return render(request,'company_pages/cmpny_view_video_resume.html',{'q1':q1,'id':id})




#-------------------------------------------------------------------------------------------#


def cmpny_view_notification(request):
    q1=notification.objects.all()
    return render(request,'company_pages/cmpny_view_notification.html',{'q1':q1})


#---------------------------------------------------------------------------------------------------------#

def cmpny_update_application_status(request):
  
    q1 = vacancy.objects.filter(company_id=request.session['cid'])

    # Extract vacancy IDs from the queryset
    vacancy_ids = [vacancy.id for vacancy in q1]

    # Filter applications based on the vacancy IDs and status
    q2 = application.objects.filter(vacancy__id__in=vacancy_ids, application_status='Shortlisted')

    return render(request, 'company_pages/cmpny_update_application_status.html', {'q2': q2})




def cmpny_set_date_interview(request,id):
    q2=interview.objects.filter(application_id=id)
   
    print(q2,'hhhhhhhhhhhhhhhhhhhhhhhhhhhhh ')
    
    if 'sub'in request.POST:
        date=request.POST['date']
        existing_interview = interview.objects.filter(application_id=id).first()

        if existing_interview:
            return HttpResponse(f"<script>alert('Interview already scheduled for this candidate ..please  click change Date button......');window.location='/cmpny_set_date_interview/{id}'</script>")
        
        q1=interview(interview_date=date,interview_status='Date Scheduled',application_id=id)
        q1.save()
        q4=application.objects.get(id=id)
        q4.application_status='Interview Scheduled'
        q4.save()
        
        return HttpResponse(f"<script>alert('scheduled interview.....');window.location='/cmpny_set_date_interview/{id}'</script>")

    return render(request,'company_pages/cmpny_set_date_interview.html',{'q2':q2,'id':id})


# def interview_chng_date(request,id1,id):
#     q3=interview.objects.get(id=id1)
#     if 'update' in request.POST:
#         date=request.POST['date']
#         q3.interview_date=date
#         q3.interview_status='Interview Postponed'
#         q3.save()
      
#         return HttpResponse(f"<script>alert('schedule cahnged.....');window.location='/cmpny_set_date_interview/{id}'</script>")
    
#     return render(request,'company_pages/cmpny_set_date_interview.html',{'q3':q3})

def interview_chng_date(request,id1,id):
    q3 = interview.objects.get(id=id1)

    if 'update' in request.POST:
        new_date = request.POST['date']

        # Check if the new date is different from the existing date
        if new_date != q3.interview_date:
            q3.interview_date = new_date
            q3.interview_status = 'Interview Postponed'
            q3.save()
            return HttpResponse(f"<script>alert('Schedule changed...');window.location='/cmpny_set_date_interview/{id}'</script>")
        else:
            return HttpResponse(f"<script>alert('No change in the interview date.');window.location='/cmpny_set_date_interview/{id}'</script>")

    return render(request, 'company_pages/cmpny_set_date_interview.html', {'q3': q3})


#--------------------------------------------------------------------------------------------------#

def cmpny_selection(request):
    q2 = vacancy.objects.filter(company_id=request.session['cid'])
    q3_set = set()

    for i in q2:
        q1 = application.objects.filter(vacancy_id=i.pk)
        for j in q1:
            q3_set.update(interview.objects.exclude(interview_status='Cancelled', application_id=j.pk))

    # Convert the set back to a list
    q3 = list(q3_set)
    return render(request, 'company_pages/cmpny_selection.html', {'q3': q3})



def select(request,id):
    q4=interview.objects.get(id=id)
    q4.interview_status='Selected'
    q4.save()
    return HttpResponse("<script>alert('Selected...');window.location='/cmpny_selection'</script>")



def reject(request,id):
    q4=interview.objects.get(id=id)
    q4.interview_status='Rejected'
    q4.save()
    return HttpResponse("<script>alert('Rejected...');window.location='/cmpny_selection'</script>")



#----------------------------------------------------------------------------------------------# ANDROID_________________#
######################################################################################################################################



def user_login(request):
    username = request.POST['uname']
    password = request.POST['psw']
    if login.objects.filter(username=username,password=password).exists():
        qa = login.objects.get(username=username,password=password)
        lid=qa.pk
        if qa.usertype == 'user':
            if user.objects.filter(login_id=lid).exists():
                q = user.objects.get(login_id=lid)
                print(q)  
                uid=q.pk
                return JsonResponse({'status':'ok','lid':lid,'uid':uid})
            else:
                return JsonResponse({'status':'no'})
        else:
            return JsonResponse({'status':'no'})
    else:
        return JsonResponse({'status':'no'})
    
    
    
    #---------------------------------------------------------------------------------------------# 


def user_reg(request):
    # Retrieve data from the request
    img = request.FILES['img']
    fname = request.POST['fname']
    lname = request.POST['lname']
    address = request.POST['address']
    gender = request.POST['gender']
    dob = request.POST['dob']
    street = request.POST['street']
    city = request.POST['city']
    state = request.POST['state']
    dis = request.POST['dis']
    pin = request.POST['pin']
    phn = request.POST['phn']
    email = request.POST['email']
    uname = request.POST['uname']
    psw = request.POST['psw']

    # Check if the email already exists
    if user.objects.filter(email=email).exists():
        return JsonResponse({'status': 'error', 'message': 'Email already exists'})

    # Check if the username already exists
    if login.objects.filter(username=uname).exists():
        return JsonResponse({'status': 'error', 'message': 'Username already exists'})

    # If email and username are unique, proceed with saving the data
    ql = login(username=uname, password=psw, usertype='user')
    ql.save()

    qt = user(first_name=fname, last_name=lname, address=address, gender=gender, dob=dob,
              street=street, city=city, state=state, district=dis, pincode=pin, phone=phn,
              email=email, image=img, login_id=ql.pk)
    qt.save()

    return JsonResponse({'status': 'ok', 'message': 'Registration success'})


#------------------------------------------------------------------------------------------------------------------#

def user_view_cmpny(request):
    q1 = company.objects.filter(status='Approved')
    companies_list = []
    for item in q1:
        company_dict = {
            'id':item.id,
            'company_name': item.company_name,
            'street': item.street,
            'city': item.city,
            'state': item.state,
            'district': item.district,
            'pincode': item.pincode,
            'phone': item.phone,
            'email': item.email,
            'website': item.website,
            'image': str(item.image),
        }
        companies_list.append(company_dict)

    return JsonResponse({'status': 'ok', 'data': companies_list})





#--------------------------------------------------------------------------------#


def user_update_skill(request):
    q1=skill.objects.all()
    skills=[]
    for i in q1:
        skills.append({"skill_name":i.skill_name,'id':i.id})
    print(skills)
    return JsonResponse({'status': 'ok', 'data':skills})
    
    
#--------------------------------------------------------------------------------------------#


def user_qualification(request):
    
    education=request.POST['education']
    field=request.POST['field']
    institution=request.POST['institution']
    year=request.POST['year']
    uid=request.POST['uid']
    print("hiiiiiiiiiiiii")
    q1=qualification(education=education,field_of_study=field,institution=institution,graduation_year=year,user_id=uid)
    q1.save()
    
    return JsonResponse({'status':'ok'}) 


#-----------------------------------------------------------------------------------------------------------#



def view_qualification(request):
    uid=request.POST["uid"]
    q2=qualification.objects.filter(user_id=uid)
    qualification_list=[]
    for i in q2:
        
        qualification_dict={
            'id':i.id,
            'education':i.education,
            'field':i.field_of_study,
            'institution':i.institution,
            'year':i.graduation_year,
            
        }
        qualification_list.append(qualification_dict)
    print(qualification_list)
    return JsonResponse({'status': 'ok', 'data':qualification_list})



def update_qualification(request):
    id=request.POST["id"]
    
    q1=qualification.objects.get(id=id)
    
    education=request.POST['education']
    field=request.POST['field']
    institution=request.POST['institution']
    year=request.POST['year']
    
    q1.education=education
    q1.field_of_study=field
    q1.institution=institution
    q1.graduation_year=year
    q1.save()
    
    return JsonResponse({'status':'ok'}) 
    


def delete_qualification(request):
    id=request.POST["id"]
    print(id,'......................................................................')
    q1=qualification.objects.get(id=id)
    q1.delete()
    
    return JsonResponse({'status':'ok'}) 
    
def fetch_qualification_details(request):
    
    id=request.POST["id"]
    q3=qualification.objects.filter(id=id)
    qualification_list=[]
    for i in q3:
        
        qualification_dict={
            'id':i.id,
            'education':i.education,
            'field':i.field_of_study,
            'institution':i.institution,
            'year':i.graduation_year,
            
        }
        qualification_list.append(qualification_dict)
    print(qualification_list)
    return JsonResponse({'status': 'ok', 'data':qualification_list})



      
    
    

#----------------------------------------------------------------------#
def add_exp(request):
    duration=request.POST['duration']
    company=request.POST['company']
    job_title=request.POST['job_title']
    
    uid=request.POST['uid']
    print("hiiiiiiiiiiiii")
    q1=experience(duration=duration,company_name=company,job_title=job_title,user_id=uid)
    q1.save()
    
    return JsonResponse({'status':'ok'}) 



def update_exp(request):
    id=request.POST['id']
    q1=experience.objects.get(id=id)
    duration=request.POST['duration']
    company=request.POST['company']
    job_title=request.POST['job_title']
    
    q1.duration=duration
    q1.company_name=company
    q1.job_title=job_title
    
    q1.save()
    return JsonResponse({'status':'ok'}) 




def delete_exp(request):
    id=request.POST['id']
    q1=experience.objects.get(id=id)
    q1.delete()
    return JsonResponse({'status':'ok'}) 
    
    
def fetch_exp_details(request):
    id=request.POST["id"]
    q2=experience.objects.filter(id=id)
    exp_list=[]
    for i in q2:
        
        exp_dict={
            'id':i.id,
            'duration':i.duration,
            'company_name':i.company_name,
            'job_title':i.job_title,
            
            
        }
        exp_list.append(exp_dict)
    print(exp_list)
    return JsonResponse({'status': 'ok', 'data':exp_list}) 

    



#--------------------------------------------------------------------#

def view_exp(request):
    uid=request.POST["uid"]
    q2=experience.objects.filter(user_id=uid)
    exp_list=[]
    for i in q2:
        
        exp_dict={
            'id':i.id,
            'duration':i.duration,
            'company_name':i.company_name,
            'job_title':i.job_title,
            
            
        }
        exp_list.append(exp_dict)
    print(exp_list)
    return JsonResponse({'status': 'ok', 'data':exp_list})


#--------------------------------------------------------------------------------#


def user_add_own_skill(request):
    uid=request.POST["uid"]
    skills=request.POST["skills"]
    i=skills.split(",")

    for j in i:
            
        if j !="":            
            if user_skill.objects.filter(skill_id=j,user_id=uid).exists() == False:
                s=user_skill(skill_id=j,user_id=uid)
                s.save()
                             
    return JsonResponse({"status":"ok"})



def user_view_skill(request):
    uid=request.POST["uid"]
    q2=user_skill.objects.filter(user_id=uid)
    skill_list=[]
    for i in q2:
        
        skill_dict={
            'id':i.id,
            'skills':i.skill.skill_name,     
            
        }
        skill_list.append(skill_dict)
    print(skill_list)
    return JsonResponse({'status': 'ok', 'data':skill_list})



def user_delete_skill(request):
    id=request.POST["id"]
    q3=user_skill.objects.get(id=id)
    q3.delete()
    return JsonResponse({"status":"ok"})
    
    
    
    
#------------------------------------------------------------------------------------#


def user_view_vacancy(request):
    cid=request.POST["cid"]
    q2=vacancy.objects.filter(company_id=cid)
    print(q2,"jjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjj")
    vac_list=[]
    for i in q2:
         
        vac_dict={
            'id':i.id,
            'job_title':i.job_title,
            'job_des':i.job_description,
            'req_exp':i.required_exp,
            'salary':i.salary,
            'date_posted':i.date_posted
        }
        
        vac_list.append(vac_dict)
    print(vac_list)
    return JsonResponse({'status': 'ok', 'data':vac_list})


#---------------------------------------------------------------------------------------------#


def user_send_application(request):
    uid=request.POST['uid']
    vac_id=request.POST['vac_id']
    date_time = datetime.datetime.now()
    date_only = date_time.date()
    
    q1=application(date_applied=date_only,application_status='pending',user_id=uid,vacancy_id=vac_id)
    q1.save()
    return JsonResponse({'status':'ok'}) 


#------------------------------------------------------------------------------------------------#

def user_view_application_status(request):
    uid=request.POST['uid']
    print(uid,"ooooooooooooooooooooooo")
    q1=application.objects.filter(user_id=uid)
    
    appli_list=[]
    
    for  i in q1:
       
       
       appli_dict={
            'id':i.id,
            'date_applied':i.date_applied,
            'application_status':i.application_status,
             'job_title': 'i.vacancy.job_title',
            'company_name': i.vacancy.company.company_name, 
            }
       print( i.vacancy.company.company_name,"ppppppppppppppppppppppppppppp")         

       
       appli_list.append(appli_dict)
    return JsonResponse({'status': 'ok', 'data':appli_list})

#------------------------------------------------------------------------------------------------------------#


def user_view_interview_status(request):
    appli_id=request.POST['appli_id']
    q1=interview.objects.filter(application_id=appli_id)
    interview_list=[]
    for i in q1:
        interview_dict={
            'id':i.id,
            'interview_date':i.interview_date,
            'interview_status':i.interview_status,
        }
        
        interview_list.append(interview_dict)
        
    return JsonResponse({'status': 'ok', 'data':interview_list})


def accept_interview(request):
    appli_id=request.POST['appli_id']
    if interview.objects.filter(application_id=appli_id).exists:
        q2=interview.objects.get(application_id=appli_id)
        q2.interview_status='Interview Attended'
        q2.save()

    
    return JsonResponse({'status':'ok'}) 

def reject_interview(request):
    appli_id=request.POST['appli_id']
    if interview.objects.filter(application_id=appli_id).exists:
        q3=interview.objects.get(application_id=appli_id)
        q3.interview_status='Interview Not Attended'
        q3.save()

    
    return JsonResponse({'status':'ok'}) 

#----------------------------------------------------------------------------------------------------#


def user_view_appointments(request):
    # appli_id=request.POST['appli_id']
    uid=request.POST['uid']
    appointment_list=[]
    q=application.objects.filter(user_id=uid)
    for j in q:
         q1=interview.objects.filter(application_id=j.pk,interview_status='Selected')
         
         for i in q1:
            appointment_dict={
                'company':i.application.vacancy.company.company_name,
                'job_title':i.application.vacancy.job_title,
                'interview_status':i.interview_status,
                
            }
            appointment_list.append(appointment_dict)
        
    return JsonResponse({'status': 'ok', 'data':appointment_list})
        
    
#-----------------------------------------------------------------------------------------------#

def user_send_complaints(request):
    complaint_text=request.POST['complaint_text']
    uid=request.POST['uid']
    q1=complaint(complaint_text=complaint_text,reply='Pending',status='Pending',user_id=uid)
    q1.save()
    return JsonResponse({'status':'ok'}) 

#--------------------------------------------------------------------------------------------#

def view_reply(request):
    uid=request.POST['uid']
    q1=complaint.objects.filter(user_id=uid)
    c_list=[]
    for i in q1:
        c_dict={
            'id':i.id,
            'complaint_text':i.complaint_text,
            'reply':i.reply,
        }
        
        c_list.append(c_dict)
        print(c_list)
        
    return JsonResponse({'status': 'ok', 'data':c_list})


#-------------------------------------------------------------------------------------#



# def upload_vdo_resume(request):
#     date_time = datetime.datetime.now()
#     date_only = date_time.date()
#     uid=request.POST['uid']
#     vdo=request.FILES['vdo']
#     title=request.POST['title']

#     des=request.POST['des']
#     q1=video_resume(video_resume=vdo,title=title,description=des,uploaded_date=date_only,user_id=uid)
#     q1.save()
#     return JsonResponse({'status':'ok'}) 
    


def upload_vdo_resume(request):
    date_time = datetime.datetime.now()
    date_only = date_time.date()
    uid = request.POST['uid']

    # Check if the user has already uploaded a video resume
    existing_resume = video_resume.objects.filter(user_id=uid).first()

    if existing_resume:
        return JsonResponse({'status': 'already_uploaded', 'resume_id': existing_resume.id})

    vdo = request.FILES['vdo']
    title = request.POST['title']
    des = request.POST['des']

    q1 = video_resume(video_resume=vdo, title=title, description=des, uploaded_date=date_only, user_id=uid)
    q1.save()
    
    return JsonResponse({'status': 'ok', 'resume_id': q1.id})




#--------------------------------------------------------------------------------------#


def update_vdo(request):
    uid=request.POST['uid']
    date_time = datetime.datetime.now()
    date_only = date_time.date()
    q1=video_resume.objects.get(user_id=uid)
    print(q1,"0000000000000000000000000000000000000000000000000")
    
    vdo = request.FILES['vdo']
    title = request.POST['title']
    des = request.POST['des']
    
    
    q1.video_resume=vdo
    q1.title=title
    q1.description=des
    q1.uploaded_date=date_only
    q1.save()
    return JsonResponse({'status':'ok'}) 


    

def view_vdo(request):
    uid=request.POST['uid']
    
    q2=video_resume.objects.get(user_id=uid)
    v_list=[]
   
    v_dict={
            'id':q2.id,
            'vdo':str(q2.video_resume),
            'title':q2.title,
            'des':q2.description,
            'date':q2.uploaded_date
        }
        
    v_list.append(v_dict)
    print(v_list)
        
    return JsonResponse({'status': 'ok', 'data':v_list})
        
    

def delete_vdo(request):
    uid=request.POST['uid']
    q1=video_resume.objects.get(user_id=uid)
    q1.delete()
    return JsonResponse({'status':'ok'}) 

    
    
#-----------------------------------------------------------------------#

import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt
# from wordcloud import WordCloud, STOPWORDS, ImageColorGenerator
import nltk
from sklearn.feature_extraction import text
import re
from nltk.corpus import stopwords
import string
from django.http import JsonResponse
data = pd.read_csv(r"C:\Users\tejas\OneDrive\Desktop\job_hire_project\job_hire_project\job_hire\static\jobs.csv")


from django.http import JsonResponse
import traceback  # Add this import for exception details

def jobs_recommendation(request):
    try:
        if request.method == 'POST':
            user_input = request.POST.get('userInput', '').strip()
            print("Received user input:", user_input)

            data = pd.read_csv(r"C:\Users\tejas\OneDrive\Desktop\job_hire_project\job_hire_project\job_hire\static\jobs.csv")

            # Convert 'Job Title' column values to lowercase for case-insensitive matching
            data['Job Title'] = data['Job Title'].str.lower()

            # Check for matching job titles
            matching_titles = data[data['Job Title'].str.contains(user_input.lower())]

            if not matching_titles.empty:
                recommendations = matching_titles.head(5)[['Job Title', 'Job Experience Required', 'Key Skills']]

                # Convert recommendations to JSON format
                response_data = {
                    'status': 'ok',
                    'data': recommendations.to_dict(orient='records')
                }
                return JsonResponse(response_data)
            else:
                response_data = {'status': 'not found'}
                return JsonResponse(response_data)

        else:
            response_data = {'status': 'error', 'message': 'Invalid request method'}
            return JsonResponse(response_data)

    except Exception as e:
        # Print full exception details to console
        traceback.print_exc()

        response_data = {'status': 'error', 'message': 'Internal Server Error'}
        return JsonResponse(response_data, status=500)





# def jobs_recommendation(Title):
#     data = pd.read_csv(r"C:\Users\HP\Desktop\sample\job_hire_project\job_hire\static\jobs.csv")

  
#     feature = data["Key Skills"].tolist()
#     tfidf = text.TfidfVectorizer(input=feature, stop_words="english")
#     tfidf_matrix = tfidf.fit_transform(feature)
#     similarity = cosine_similarity(tfidf_matrix)

#     indices = pd.Series(data.index, index=data['Job Title']).drop_duplicates()
#     index = indices[Title]
#     similarity_scores = list(enumerate(similarity[index]))
#     similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
#     top_similarities = similarity_scores[1:6]  # Exclude the input job itself
#     news_indices = [i[0] for i in top_similarities]
#     return data[['Job Title', 'Job Experience Required', 'Key Skills']].iloc[news_indices]

    

    




# def user_chg_psw(request):
#     email_and=request.POST['email']
    
#     new_psw=request.POST['new_psw']
#     uid=request.POST['uid']
#     q3=user.objects.get(id=uid)
#     email=q3.email
#     lid=q3.login_id
#     q4=login.objects.get(id=lid)
   
#     p=q4.password
#     if email_and==email:
#         q4.password=new_psw
#         q4.save()
#         return JsonResponse({'status':'ok','message': 'Successfully  Updated'})
    
#     else:
#         return JsonResponse({'status': 'error', 'message': 'Email Is Not exists'})
    


        
    
    
  
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth import get_user_model
from django.contrib.auth.views import PasswordResetView
from django.utils.decorators import method_decorator
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.csrf import csrf_protect
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.template.loader import render_to_string
from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.http import JsonResponse

User = get_user_model()

class CustomPasswordResetView(PasswordResetView):
    email_template_name = 'registration/password_reset_email.html'
    success_url = reverse_lazy('password_reset_done')

    @method_decorator(sensitive_post_parameters())
    @method_decorator(csrf_protect)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def form_valid(self, form):
        opts = {
            'use_https': self.request.is_secure(),
            'token_generator': default_token_generator,
            'from_email': None,
            'email_template_name': self.email_template_name,
            'subject_template_name': 'registration/password_reset_subject.txt',
            'request': self.request,
            'html_email_template_name': None,
        }
        form.save(**opts)
        return JsonResponse({'status': 'ok', 'message': 'Email sent successfully'})

    def form_invalid(self, form):
        return JsonResponse({'status': 'error', 'message': 'Invalid form data'})
    
    


from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.http import JsonResponse

def reset_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        new_password = request.POST.get('new_psw')

        # Check if the email exists in the User table
        try:
            user1 = user.objects.get(email=email)
            l=user1.login_id
            l1=login.objects.get(id=l)
            l1.password = new_password
            l1.save()
            return JsonResponse({'status': 'ok', 'message': 'Password reset successfully'})

        except User.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'User not found'})

        # Set the new password for the user
      


    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})



from django.core.exceptions import ObjectDoesNotExist

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def and_forgot_password(request):
    email1 = request.POST.get('email')
    print(email1,"=========")

    # try:
    student_obj = user.objects.filter(email=email1)
    print(student_obj,"+++++++++++++++++++++++")
    if student_obj.exists():
    # except ObjectDoesNotExist:
        # If no student with the given email exists, return a JsonResponse indicating failure
        # return JsonResponse({"status": "no", "message": "No account found with this email."})
    
    # If a student with the given email exists
        login1 = login.objects.get(id=student_obj[0].login.id)

        # Check if the entered email matches the email used for registration
        if email1 == student_obj[0].email:
            # If the emails match, proceed to send the password email
            s = smtplib.SMTP(host='smtp.gmail.com', port=587)
            s.starttls()
            s.login("jobhiresystem@gmail.com", "qrpg refx ntlh hbjh")

            msg = MIMEMultipart()
            msg['From'] = "jobhiresystem@gmail.com"
            msg['To'] = email1
            msg['Subject'] = "Your Password for Job Hiring"
            body = "Your Password is:- - " + str(login1.password)
            msg.attach(MIMEText(body, 'plain'))
            s.send_message(msg)

            return JsonResponse({"status": "ok", "message": "Password sent to your email."})
        else:
            # If the emails don't match, return a JsonResponse indicating failure
            return JsonResponse({"status": "no", "message": "Entered email does not match the registered email."})
    else:
        
        return JsonResponse({"status": "no", "message": "Entered email does not match the registered email."})
    




def logout(request):
    
    request.session['logid']="lo"
    return HttpResponse("<script>alert('Logout...');window.location='/login'</script>")