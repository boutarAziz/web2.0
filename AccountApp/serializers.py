from AccountApp.models import Speciality
from rest_framework import serializers

class SpecialitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Speciality
        fields = '__all__'
        read_only_fields = ('created_at','update_at')
