

from django.shortcuts import render
from django.http import HttpResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import General
from .serializers import GeneralSerializer

def show(request):
    return HttpResponse("DmannEngg - General Module")

@api_view(['GET'])
def general_api(request):
    generals = General.objects.all().order_by('-created_at')
    serializer = GeneralSerializer(generals, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def general_create(request):
    serializer = GeneralSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def general_update(request, pk):
    try:
        general = General.objects.get(pk=pk)
    except General.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    serializer = GeneralSerializer(general, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def general_delete(request, pk):
    try:
        general = General.objects.get(pk=pk)
    except General.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    general.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
