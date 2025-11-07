from django.urls import path
from . import views
from .views import job_list, job_create, job_detail, register, custom_logout, dashboard, job_edit, job_delete, dashboard_my_jobs, edit_profile, apply_job, job_applications, my_applications, send_message, inbox, conversation_thread

urlpatterns = [
    path('', job_list, name='job_list'),  # Root of the jobs app
    path('create/', job_create, name='job_create'),
    path('job/<int:pk>/', job_detail, name='job_detail'),
    path('register/', register, name='register'),
    path('logout/', custom_logout, name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('job/<int:pk>/edit/', job_edit, name='job_edit'),
    path('job/<int:pk>/delete/', job_delete, name='job_delete'),
    path('dashboard/my-jobs/', dashboard_my_jobs, name='dashboard_my_jobs'),
    path('dashboard/edit-profile/', edit_profile, name='edit_profile'),
    path('job/<int:pk>/apply/', apply_job, name='apply_job'),
    path('job/<int:pk>/applications/', job_applications, name='job_applications'),
    path('my-applications/', my_applications, name='my_applications'),
    path('job/<int:job_id>/message/<int:recipient_id>/', send_message, name='send_message'),
    path('inbox/', inbox, name='inbox'),
    path('job/<int:job_id>/conversation/<int:user_id>/', conversation_thread, name='conversation_thread'),
]