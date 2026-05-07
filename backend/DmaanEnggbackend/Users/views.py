
from django.http import HttpResponse
from django.db import connection

def show(request):
    return HttpResponse("DmannEngg")

try:
    connection.ensure_connection()
    print("Database is connected!")
except:
    print("Database is NOT connected:")
    
# cursor = connection.cursor()
# 
# 
# cursor.execute("SELECT * FROM user;")  
# User = cursor.fetchall()
# 
# print("user table data =",User)



from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Users
from .serializers import UserSerializer
from django.shortcuts import get_object_or_404



class UserListCreateView(APIView):
    def get(self, request):
        users = Users.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User created successfully :)"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UserDetailView(APIView):
    def get(self, request, id):
        user = get_object_or_404(Users, id=id)
        serializer = UserSerializer(user)
        return Response(serializer.data)
    
    def put(self, request, id):
        user = get_object_or_404(Users, id=id)
        serializer = UserSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User updated successfully"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        user = get_object_or_404(Users, id=id)
        user.status = False
        user.save()
        return Response({"message": "User deleted succesfully."}, status=status.HTTP_204_NO_CONTENT)


class GetUserByEmail(APIView):
    def post(self, request, email):
        try:
            user = get_object_or_404(Users, email=email)
            serializer = UserSerializer(user)
            return Response({
                'status': 'success',
                'message': 'User retrieved successfully',
                'data': serializer.data
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'status': 'error',
                'message': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
