from Task.models import * 
from rest_framework import serializers

class Noteserializers(serializers.ModelSerializer):
    class Meta:
        model = Note_details
        fields = [   'Note_title' , 'Note_description']