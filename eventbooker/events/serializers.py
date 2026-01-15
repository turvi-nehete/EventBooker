from rest_framework import serializers   # base class for all serializers
from .models import User, Event          # import your models

class UserSerializer(serializers.ModelSerializer): #automatically creates fields based on your model.
    class Meta:
        model = User           # which model this serializer represents
        fields = ['user_id', 'username', 'email', 'gender', 'user_DOB', 'user_type']
        

class EventSerializer(serializers.ModelSerializer):
    created_by = UserSerializer(read_only=True)

#     Uses the UserSerializer inside the EventSerializer.eg-{
#             "event_id": 5,
#             "name": "Tech Summit",
#             "created_by": {
#                             "user_id": 1,
#                             "username": "sakshi",
#                             "email": "sakshi@gmail.com"
#                              }}
        
    class Meta:
        model = Event
        fields = ['event_id', 'name', 'description', 'date', 'time', 'location',
                  'capacity', 'tickets_booked', 'ticket_id','category','price','created_by']
        read_only_fields = ['event_id', 'created_by', 'tickets_booked']#So it appears in GET responses but is ignored in POST/PUT (user can’t modify it).

    


