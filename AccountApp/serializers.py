from AccountApp.models import Speciality, Patient
from rest_framework import serializers

class SpecialitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Speciality
        fields = '__all__'
        read_only_fields = ('created_at','update_at')


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = (
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
            'password',
            'national_id',
            'phone',
            'birth_date',
            'created_at',
            'update_at',
        )
        read_only_fields = ('created_at', 'update_at')
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        patient = Patient(**validated_data)
        if password:
            patient.set_password(password)
        patient.save()
        return patient

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance
