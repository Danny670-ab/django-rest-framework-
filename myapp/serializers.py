from rest_framework import serializers
from .models import Danny

class DannySerializer(serializers.ModelSerializer):
    class Meta:
        model = Danny
        fields = '__all__'