from django.contrib.auth import get_user_model
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import make_password, check_password
from .models import User, Token
from .authentication import CustomTokenAuthentication
from rest_framework.permissions import IsAuthenticated



User = get_user_model()

# -------------------- SIGNUP --------------------
@api_view(['POST'])
def signup(request):
    data = request.data

    # Get details from request
    first_name = data.get('name', '')
    email = data.get('email')
    password = data.get('password')
    gender = data.get('gender', '')
    user_type = data.get('user_type', '')
    dob = data.get('user_DOB', None)

    # Check if any important field is missing
    if not first_name or not email or not password:
        return Response({"error": "Name, email, and password are required!"}, status=400)

    # Check if email already exists
    if User.objects.filter(email=email).exists():
        return Response({"error": "This email is already registered!"}, status=400)

    # Create user (hash the password for safety)
    user = User.objects.create(
        first_name=first_name,
        email=email,
        username=email,
        # password=password,
        gender=gender,
        user_DOB=dob,
        user_type=user_type
    )

    user.set_password(password)# hashes the password
    user.save() #puts it in database

    # Create token for user
    token = Token.objects.create(user=user)

    # Send back success message
    return Response({
        "message": "Signup successful!",
        "user_id": user.user_id,
        "token": token.key
    }, status=201)


# -------------------- LOGIN --------------------
@api_view(['POST'])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')

    if not email or not password:
        return Response({"error": "Email and password are required!"}, status=400)

    # Check if user exists
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({"error": "Invalid email or password!"}, status=400)

     # Uses Django's built-in password check (hashed password)
    if not user.check_password(password):
        return Response({"error": "Invalid email or password!"}, status=400)

    # Get or create token
    token, created = Token.objects.get_or_create(user=user)

    return Response({
        "message": "Login successful!",
        "user_id": user.user_id,
        "name": user.first_name,
        "token": token.key
    })


# -------------------- LOGOUT --------------------
@api_view(['POST'])
@authentication_classes([CustomTokenAuthentication])
@permission_classes([IsAuthenticated])

def logout(request):
    # Delete token to log out user
    # token = request.auth
    # if token:
    #     token.delete()
    return Response({"message": "Logged out successfully!(token still valid)"})


