"""job_hire URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from.import views

urlpatterns = [
    path('',views.public_home),
    path('login',views.logins),
    path('logout',views.logout),
    path('admin_home',views.admin_home),
    path('admin_approve_cmpny',views.admin_approve_cmpny),
    path('cmpny_accept/<id>',views.cmpny_accept),
    path('cmpny_reject/<id>',views.cmpny_reject),
    path('admin_skill_management',views.admin_skill_management),
    path('skill_upd/<id>',views.skill_upd),
    path('skill_del/<id>',views.skill_del),
    path('admin_view_users',views.admin_view_users),
    path('admin_view_vacancy',views.admin_view_vacancy),
    path('admin_view_complaints',views.admin_view_complaints),
    path('admin_reply/<id>',views.admin_reply),
    path('admin_send_notification',views.admin_send_notification),


#########################################################

    path('user_home',views.user_home),
    path('user_upd_skill',views.user_upd_skill),
    path('del_skl/<id>',views.del_skl),


######################################################################
    
    path('cmpny_home',views.cmpny_home),
    path('cmpny_reg',views.cmpny_reg),
    path('cmp_change_psw',views.cmp_change_psw),

    path('cmpny_mng_vac',views.cmpny_mng_vac),
    path('cmpny_upd/<id>',views.cmpny_upd),
    path('cmpny_del/<id>',views.cmpny_del),
    path('cmpny_view_request',views.cmpny_view_request),
    path('cmpny_view_profile/<ap_id>/<u_id>',views.cmpny_view_profile),
    path('short_list/<id>',views.short_list),
     path('reject_req/<id>',views.reject_req),
    path('cmpny_set_date_interview/<id>',views.cmpny_set_date_interview),
    path('interview_chng_date/<id1>/<id>',views.interview_chng_date),

    path('cmpny_update_application_status',views.cmpny_update_application_status),
    path('cmpny_selection',views.cmpny_selection),
    path('select/<id>',views.select),
    path('reject/<id>',views.reject),
    
    path('cmpny_view_notification',views.cmpny_view_notification),
    path('cmpny_view_video_resume/<u_id>',views.cmpny_view_video_resume),
    path('view_vdo',views.view_vdo),
   
    
 
    
    
    
    ########################################################################################
    
    path('user_login',views.user_login),
    path('user_reg',views.user_reg),
    path('user_view_cmpny',views.user_view_cmpny),
    path('user_qualification',views.user_qualification),
    path('view_qualification',views.view_qualification),
    path('view_exp',views.view_exp),
    path('add_exp',views.add_exp),
    
    
    path('user_update_skill',views.user_update_skill),
    path("user_add_own_skill",views.user_add_own_skill),
    path('user_view_skill',views.user_view_skill),
    path('user_delete_skill',views.user_delete_skill),
    
    
    path('user_view_vacancy',views.user_view_vacancy),
    path('user_send_application',views.user_send_application),
    path('user_view_application_status',views.user_view_application_status),
    path('user_view_interview_status',views.user_view_interview_status),
    path('accept_interview',views.accept_interview),
    path('reject_interview',views.reject_interview),
    path('user_view_appointments',views.user_view_appointments),
    path('user_send_complaints',views.user_send_complaints),
    path('view_reply',views.view_reply),
    path('update_qualification',views.update_qualification),
    path('delete_qualification',views.delete_qualification),
    path('update_exp',views.update_exp),
    path('delete_exp',views.delete_exp),
    path('upload_vdo_resume',views.upload_vdo_resume),
     path('update_vdo',views.update_vdo),
     path('delete_vdo',views.delete_vdo),
     path('fetch_qualification_details',views.fetch_qualification_details),
     path('fetch_exp_details',views.fetch_exp_details),
     path('jobs_recommendation',views.jobs_recommendation),
    path('user_chg_psw',views.reset_password),
        path('password_reset/', views.CustomPasswordResetView.as_view(), name='password_reset'),

    path('and_forgot_password',views.and_forgot_password)

     






    
]
