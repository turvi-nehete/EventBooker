from rest_framework import permissions
#imports DRF’s permissions module so we can extend its permission base classes and use constants.

class IsOrganizerOrReadOnly(permissions.BasePermission):#defines a new permission class named IsOrganizerOrReadOnly that inherits from DRF’s BasePermission. This is the object DRF will call to check if a request is allowed.
    
    # Custom permission:
    # - Organizers: Full CRUD access
    # - Attendees: Read-only (GET, HEAD, OPTIONS)
    

    def has_permission(self, request, view):
        # SAFE_METHODS = ('GET', 'HEAD', 'OPTIONS')

        if request.method in permissions.SAFE_METHODS:
            return True  # everyone can read
        
        return request.user.is_authenticated and request.user.user_type == 'organizer'

class IsAdminOrSelf(permissions.BasePermission):

    """
    Allow users to access their own data.
    Admins (is_staff) can access everyone.
    """

    def has_object_permission(self, request, view, obj):

        # Admins can do anything
        if request.user.is_staff:
            return True

        # Regular users: can only view/update their own profile
        return obj == request.user
        #Allow this action only if the object being accessed is the same user who is making the request
        # If Sakshi (id=3) tries to view /api/users/3/ → ✅ allowed
        # (obj = user 3, request.user = user 3 → True)

        # If Sakshi tries to view /api/users/4/ → 🚫 denied
        # (obj = user 4, request.user = user 3 → False)