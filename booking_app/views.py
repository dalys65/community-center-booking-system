from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import CreateView
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import * 
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect

def index(request):
       user = request.user
       if user.is_anonymous:
           #if user isnt logged in 
           return render(request, 'index.html')
      
       elif user.is_superuser:
           return render(request, 'organiser_dashboard.html')
      
       elif user.user_type == 'member':
               # user is student
           return render(request, 'member_dashboard.html')
      
       elif user.user_type == 'organiser':
           # user is teacher
           return render(request, 'organiser_dashboard.html')
       else:
           # not logged in at all
           # either show generic landing page
           # or redirect to login
           return render(request, 'index.html')


# User signup view (registration)
class UserSignupView(CreateView):
    model = User
    form_class = UserSignupForm
    template_name = 'user_signup.html'

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect('/')

class UserLoginView(LoginView):
    template_name='login.html'


def logout_user(request):
    logout(request)
    return redirect("/")


@login_required
def activity_booking(request):
    user = request.user
    if user.user_type == 'organiser':
        if request.method == 'POST':
            # the user has pressed "submit" and is sending us data to store
            form = ActivityBooking(request.POST)
            if form.is_valid():
                # if the form is valid
                activity = form.save(commit=False)
                activity.user_id = user
                activity.save()
                return redirect('activity_timetable_org')# does not exist yet
            else:
                return render(request, 'activity_booking.html', {'form': form})
        else:
            # if the user is trying to view the form
            form = ActivityBooking()
            return render(request, 'activity_booking.html', {'form': form})
    
    else:
        return render(request, 'member_dashboard.html')


@login_required
def activity_timetable_o(request):
    user = request.user
    if user.user_type == 'organiser':
        activity = Activity.objects.filter(user_id=user).order_by('date')
        return render(request, 'activity_timetable_org.html', {'activity':activity})
    
    else:
        return render(request, 'member_dashboard.html')


@login_required
def individual_activity(request, aid):
    activity = Activity.objects.get(id=aid)
    return render(request, 'individual_activity.html', {'activity': activity})


@login_required
def delete_activity(request, aid):
    activity = get_object_or_404(Activity, id=aid)
    activity.delete()
    messages.success(request, "Activity booking successfully removed.")
    return redirect('activity_timetable_org')


# Book an activity (member only)
@login_required
def register_activity(request):
    user = request.user
    if user.user_type != 'member':
        return redirect('activity_list')

    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.user_id = user
            registration.save()
            return redirect('member_timetable')
    else:
        form = RegistrationForm()

    return render(request, 'activity_registration.html', {'form': form})



@login_required
def my_timetable(request):
    user = request.user

    # If user is an organiser → show activities they created
    if user.user_type == 'organiser':
        activities = Activity.objects.filter(user_id=user).order_by('date', 'start_time')

    # If user is a member → show activities they have registered for
    else:
        activities = Activity.objects.filter(registration__user_id=user).order_by('date', 'start_time')

    return render(request, 'activity_timetable_mem.html', {'activities': activities})
