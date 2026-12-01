from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from rest_framework import authentication,permissions
from units.models import Modules
from units.serializers import ModuleSerializer
from accounts.permissions import IsTrainer

# Create your views here.

class ModuleCreateView(CreateAPIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated,IsTrainer]
    serializer_class=ModuleSerializer
    queryset=Modules.objects.all()


