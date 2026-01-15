from django.db import models
import binascii, os
from django.utils import timezone
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    user_id=models.AutoField(primary_key=True)#AutoField creates a unique ID for every user automatically
    
    # name = models.CharField(max_length=100)#A short text field with 100 chars
    email = models.EmailField(unique=True)#EmailField automatically checks if input looks like a real email,no two users can have the same email.
    # password = models.CharField(max_length=100)

    gender = models.CharField(max_length=10)
    user_DOB = models.DateField(null=True, blank=True)#null=True → database can store it as empty.blank=True → form input can leave it empty too.
    user_type = models.CharField(max_length=20)  # 'organizer','attendee'

    
    USERNAME_FIELD = 'email'   # use email to login
    REQUIRED_FIELDS = []       # no username required
    
    def __str__(self):
        return self.username
    #his tells Django what to show when you print a User object.


class Event(models.Model):
    event_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=200)
    capacity = models.PositiveIntegerField()#Only allows positive numbers
    tickets_booked = models.PositiveIntegerField(default=0)
    booked_at = models.DateTimeField(auto_now_add=True)
    category = models.CharField(max_length=100,default="general",null=True, blank=True) 
    # category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)

    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00) 
    ticket_id = models.CharField(max_length=50, unique=True)


    # relationships
    created_by = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='created_events'
    )
        # ForeignKey means each event is created by one user,
        # but a user can create many events → (1 → N).
        # on_delete=models.CASCADE → if the user is deleted, all their events are deleted too.
        # related_name='created_events' → lets you get all events created by a user:
    
    attendees = models.ManyToManyField(
        User, related_name='attending_events', blank=True
    )
        #Many users can attend many events — a many-to-many relationship.
        #related_name='attending_events' → you can get events a user attends
        #blank=True → allows the field to be empty (e.g., before any attendees join).

    def __str__(self):
        return self.name
    
class Token(models.Model):
    key = models.CharField(max_length=40, primary_key=True)
    user = models.OneToOneField(User, related_name='custom_auth_token', on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    
    #This method runs when you save a Token object.
    #If no token key is set, it generates a random string (20 bytes, safe for security) and stores it in key.
    #MEANING IN WORD

    def save(self, *args, **kwargs):
        if not self.key:
            self.key = binascii.hexlify(os.urandom(20)).decode()
            
       # os.urandom(20) → makes 20 random bytes
       #  #binascii.hexlify() → converts them into a readable 40-character hexadecimal string (safe for URLs)
        return super().save(*args, **kwargs)

    def __str__(self):
        return f"Token for {self.user.email}"