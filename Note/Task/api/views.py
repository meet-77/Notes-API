from Task.api.serializers import * 
from Task.models import * 
from rest_framework import viewsets 
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated



class Noteviews(viewsets.ModelViewSet):
    queryset = Note_details.objects.all()
    serializer_class = Noteserializers
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]