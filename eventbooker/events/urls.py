# events/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views                # your existing auth views
from .views_event import EventViewSet   # imports your EventViewSet
from .views_user import UserViewSet 

# Create router for EventViewSet (contains CRUD routes(urls) )
router = DefaultRouter()
router.register(r'events', EventViewSet, basename='event')
router.register(r'users', UserViewSet)

urlpatterns = [
    #  Authentication routes 
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

    #  Event CRUD routes (handled by router)
    path('', include(router.urls)),   # adds /events/, /events/<id>/ and all
]
