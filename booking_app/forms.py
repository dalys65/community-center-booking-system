from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.forms import ModelForm, ModelChoiceField
from .models import *
from django.db import transaction
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import datetime


class UserSignupForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['user_type', 'username', 'first_name', 'last_name']

    @transaction.atomic
    def save(self):
        user = super().save(commit=False)
        user.is_admin = False
        user.save()
        return user


class UserLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super(UserLoginForm, self).__init__(*args, **kwargs)
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'Your password'}))


class ActivityBooking(ModelForm):
    date = forms.DateField(widget=forms.widgets.DateInput(attrs={'type': 'date'}))
    start_time = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time'})
    )
    class Meta:
        model = Activity
        fields = ['name', 'description', 'date','start_time', 'duration', 'room', 'maximum_participants']

    
    # cleaned_data validated form input fields and their values.
    def clean(self):
        duration = self.cleaned_data['duration']
        date = self.cleaned_data['date']
        room = self.cleaned_data['room']
        start_time = self.cleaned_data['start_time']

        if date < timezone.now().date():
            raise forms.ValidationError(message='Date cannot be in the past')

        activities = Activity.objects.filter(date=date, room=room)
        
        for activity in activities:

    # Check if there is any overlap between the new booking and existing ones
            if not (end_time <= booking.start_time or start_time >= booking.end_time):
                raise forms.ValidationError('This time slot is already booked')
                
        return self.cleaned_data



class RegistrationForm(ModelForm):
    class Meta:
        model = Registration
        fields = ['activity']
