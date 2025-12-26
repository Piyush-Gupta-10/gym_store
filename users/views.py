from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from django.shortcuts import get_object_or_404
from .models import User
from .serializers import UserSerializer


class UserListView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True, context={"request": request})
        return Response({"success": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    def post(self, request):
        serializer = UserSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            serializer.save()
            return Response({"success": True, "data": serializer.data}, status=status.HTTP_201_CREATED)
        return Response({"success": False, "errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


class UserDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request, user_id=None):
        # If no user_id provided, return current user's profile
        if user_id is None:
            user_instance = request.user
        else:
            # Only allow admin/staff to view other users
            if not request.user.is_staff and user_id != request.user.id:
                return Response({"success": False, "error": "Permission denied"}, status=status.HTTP_403_FORBIDDEN)
            user_instance = get_object_or_404(User, id=user_id)
        
        serializer = UserSerializer(user_instance, context={"request": request})
        return Response({"success": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    def put(self, request, user_id=None):
        # If no user_id provided, update current user's profile
        if user_id is None:
            user_instance = request.user
        else:
            # Only allow admin/staff to update other users, or users to update themselves
            if not request.user.is_staff and user_id != request.user.id:
                return Response({"success": False, "error": "Permission denied"}, status=status.HTTP_403_FORBIDDEN)
            user_instance = get_object_or_404(User, id=user_id)
        
        serializer = UserSerializer(user_instance, data=request.data, partial=True, context={"request": request})
        if serializer.is_valid():
            serializer.save()
            return Response({"success": True, "data": serializer.data}, status=status.HTTP_200_OK)
        return Response({"success": False, "errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, user_id):
        # Only allow admin/staff to delete users
        if not request.user.is_staff:
            return Response({"success": False, "error": "Permission denied"}, status=status.HTTP_403_FORBIDDEN)
        
        user_instance = get_object_or_404(User, id=user_id)
        user_instance.delete()
        return Response({"success": True, "message": "User deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


class LoginView(APIView):
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        
        if email and password:
            user = authenticate(request, username=email, password=password)
            if user:
                serializer = UserSerializer(user, context={"request": request})
                return Response({"success": True, "data": serializer.data, "message": "Login successful"}, status=status.HTTP_200_OK)
            else:
                return Response({"success": False, "error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
        else:
            return Response({"success": False, "error": "Email and password are required"}, status=status.HTTP_400_BAD_REQUEST)
