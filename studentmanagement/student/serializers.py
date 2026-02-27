from rest_framework.serializers import ModelSerializer
from .models import *

class studentSerializer(ModelSerializer):
    class Meta:
        model = student
        fields = '__all__'

class teacherSerializer(ModelSerializer):
    class Meta:
        model = teacher
        fields = '__all__'
        
class ranksheetSerializer(ModelSerializer):
    class Meta:
        model = ranksheet
        fields = '__all__'