from django.urls import path
from . import views
from .forms import *

urlpatterns = [
   path('', views.index, name="index"),
   path('member_dashboard/', views.index, name='member-dashboard'),
   path('organiser_dashboard/', views.index, name='organiser-dashboard'),
   path('signup/', views.UserSignupView.as_view(), name='signup'), 
   path('login/',views.LoginView.as_view(template_name="login.html", authentication_form=UserLoginForm), name='login'),
   path('logout/', views.logout_user, name="logout"),
   path('activitybooking/', views.activity_booking, name="activity_booking"),
   path('activity_timetable_org/', views.activity_timetable_o, name="activity_timetable_org"),
   path('activity_timetable_org/<int:aid>/', views.individual_activity, name="individual-activity"),
   path('activity_timetable_org/<int:aid>//delete/', views.delete_activity, name='delete-activity'),
   path('activity_registration/', views.register_activity, name="activity_registration"),
   path('activity_timetable_mem/', views.my_timetable, name="member_timetable")

] 
