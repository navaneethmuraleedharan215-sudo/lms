from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import authentication,permissions
from courses.serializers import CourseSerializers
from courses.models import Course
from accounts.permissions import IsTrainer

# Create your views here.
class CourseListcreateView(ListAPIView,CreateAPIView):
    
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsTrainer]
    serializer_class=CourseSerializers
    queryset=Course.objects.all()

class CourseRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    
    # authentication_classes=[authentication.TokenAuthentication]
    # permission_classes=[IsOwner]
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=CourseSerializers
    queryset=Course.objects.all()