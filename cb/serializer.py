from rest_framework import serializers
from .models import BotModel
class ChatSerializer(serializers.Serializer):
    message=serializers.CharField()

class BotSerializer(serializers.ModelSerializer):
    class Meta:
        model=BotModel
        fields="__all__"
        extra_kwargs = {"password": {"write_only": True}}

    def validate_string(self,value):
        if len(value)<2:
            raise serializers.ValidationError("Message is too short")
        return value