#event CRUD
# events/views_event.py

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Event
from .serializers import EventSerializer
from .authentication import CustomTokenAuthentication  # so it uses your token auth
from .permissions import IsOrganizerOrReadOnly

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()                    # gets all events
    serializer_class = EventSerializer                # tells how to convert it to JSON
    # POST /events/ → create event
    # GET /events/ → list all
    # GET /events/{id}/ → view one
    # PUT /events/{id}/ → update
    # DELETE /events/{id}/ → delete

    authentication_classes = [CustomTokenAuthentication]  # so only logged-in users can create/update/delete, u have to send token when u perform these 
    permission_classes = [IsOrganizerOrReadOnly]      # attendee can view(GET), but only organizers can modify(POST, PUT, DELETE)

    # Whenever someone creates an event, mark them as the creator.This is a default hook provided by drf
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
        # serializer.save() creates the event.
        # self.request.user is the currently logged-in user.

     # FILTERING 
    def get_queryset(self): #default by drf to filter search sort

        qs = Event.objects.all().order_by("date", "time")
        params = self.request.query_params #to read from url
        
        #STRING
        # name -( partial case-insensitive )
        name = params.get("name")
        if name:
            qs = qs.filter(name__icontains=name)#Implements the “search in title” behavior (e.g., ?name=con matches “Concert”). looks for substring

        # 2) location - case-insensitive exact
        location = params.get("location")
        if location:
            qs = qs.filter(location__iexact=location)

        # 3) category - case-insensitive exact
        category = params.get("category")
        if category:
            qs = qs.filter(category__iexact=category)
        
        #NUMBERS
        # 4) price range filters
        price_min = params.get("price_min")
        if price_min:
            try:
                qs = qs.filter(price__gte=float(price_min))
            except ValueError:
                pass

        price_max = params.get("price_max")
        if price_max:
            try: #if user sends non numeric value , we ignore it 
                qs = qs.filter(price__lte=float(price_max)) #we convert price to float
            except ValueError:
                pass

        #DATE
        from django.utils.dateparse import parse_date
        date_from = params.get("date_from")
        # date__gte / date__lte - its like strat and end of a range
       
        if date_from:
            dt = parse_date(date_from) #we dont use .get here cause we first pass it to the func to make it a date obj
            if dt:
                qs = qs.filter(date__gte=dt)

        date_to = params.get("date_to")
        if date_to:
            dt = parse_date(date_to)
            if dt:
                qs = qs.filter(date__lte=dt)

        # Capacity filter (custom) .similar to price but int
        capacity_min = params.get("capacity_min")
        if capacity_min:
            try:
                qs = qs.filter(capacity__gte=int(capacity_min))
            except ValueError:
                pass

        capacity_max = params.get("capacity_max")
        if capacity_max:
            try:
                qs = qs.filter(capacity__lte=int(capacity_max))
            except ValueError:
                pass

        #  Search
        from django.db.models import Q #lets u build comlex queries
        search = params.get("search")
        if search:
            qs = qs.filter(Q(name__icontains=search) | Q(description__icontains=search))
            #Returns events where name,description contains the search term 

        #  Sorting 
        ordering = params.get("ordering")
        if ordering:
            # allowed = ["date", "price"] #safety
            field = ordering.lstrip("-") #removes the leading - in query
            if field: #in allowed:
                qs = qs.order_by(ordering) #shows results from lowest to highest

        return qs
    
