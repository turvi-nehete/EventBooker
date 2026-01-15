# events/authentication.py
from rest_framework.authentication import BaseAuthentication
from rest_framework import exceptions
from .models import Token

class CustomTokenAuthentication(BaseAuthentication):
    keyword = 'Token'

    def authenticate(self, request):
        auth = request.META.get('HTTP_AUTHORIZATION', '')
        if not auth:
            return None  # No auth header -> allow other auth methods or unauthenticated
        parts = auth.split()
        if parts[0] != self.keyword:
            return None
        if len(parts) != 2:
            raise exceptions.AuthenticationFailed('Invalid Authorization header. Use: Token <key>')
        key = parts[1]
        try:
            token = Token.objects.get(key=key)
        except Token.DoesNotExist:
            raise exceptions.AuthenticationFailed('Invalid token')
        return (token.user, token)  # request.user, request.auth
