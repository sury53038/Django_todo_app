from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('delete/<int:task_id>/', views.task_delete, name='task_delete'),
    path('toggle/<int:task_id>/', views.task_toggle, name = 'task_toggle'),
    path('edit/<int:task_id>/',views.task_edit, name = 'task_edit'),
    path('signup/', views.user_signup, name = 'signup'),
    path('login/', views.user_login, name = 'login'),
    path('logout/', views.user_logout, name = 'logout'),

]
