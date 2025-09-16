from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework import status
from .models import Danny
from .serializers import DannySerializer

# Create your views here.
class DannylistView(APIView):
    def get(self, request):
        dannys = Danny.objects.all()
        serializer = DannySerializer(dannys, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DannySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)