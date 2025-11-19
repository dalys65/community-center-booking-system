from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    User_types = (
        ('organiser', 'Organiser'),
        ('member', 'Member'),
    )
    username = models.CharField(max_length=128, unique=True)
    user_type = models.CharField(max_length=10, choices=User_types, default='organiser')
    first_name = models.CharField(max_length=40, blank=True)
    last_name = models.CharField(max_length=40, blank=True)
    

class Room(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=40, null=False)
    number = models.IntegerField(default=1, null=False)
    number_of_seats = models.IntegerField(default=100, null=False)

    def __str__(self):
        return self.name


class Activity(models.Model):

    activity_types = [
        ('event', 'Event'),
        ('workshop', 'Workshop'),
        ('class', 'Class'),
    ]

    durations = [
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
        ('5', '5'),
        ('6', '6'),
        ('7', '7'),
        ('8', '8'),
        ('9', '9'),
        ('10', '10'),
    ]

    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=40, null=False)
    description = models.CharField(max_length=40, null=False)
    date = models.DateField(blank=True, null=True)
    start_time = models.TimeField(null=False, blank=False)
    duration = models.IntegerField()
    room = models.ForeignKey(Room, on_delete=models.CASCADE, default=False)
    activity_type = models.CharField(max_length=10, choices=activity_types, default=False)
    maximum_participants = models.IntegerField(default=100)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, default=False)

    def __str__(self):
        return self.name


class Registration(models.Model):
    id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, default=False)
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, default=1)