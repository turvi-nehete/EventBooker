#user CRUD
from rest_framework import viewsets, permissions #viewsets — to create CRUD automatically
from django.contrib.auth import get_user_model
from .serializers import UserSerializer #UserSerializer — to convert user objects to JSON
from .authentication import CustomTokenAuthentication 

User = get_user_model()

class UserViewSet(viewsets.ModelViewSet):#Makes a ViewSet with all CRUD (create, list, retrieve, update, delete) ready.
    
    queryset = User.objects.all() #All user records from DB.
    serializer_class = UserSerializer #Converts user objects to JSON (and back).
    authentication_classes = [CustomTokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    #But right now, everyone who is logged in can see all users — that’s not what we want.
    #regular users can only access their own profile, but admins can access all users.
    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:  
            return User.objects.all()
        return User.objects.filter(id=user.id) 
# Django calls get_queryset() every time a request hits the endpoint.
# If the current user is an admin (is_staff=True),
#   they can see all users.
# If they’re a normal user,
#   they’ll only get their own profile.