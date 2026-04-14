from rest_framework import serializers

from main.models import models as models

class OrderFoodSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Order_food
        fields = "__all__"

    def to_representation(self, instance):
        data =  super().to_representation(instance)
        data["created_at"] = instance.created_at.strftime("%Y-%m-%d %H:%M")
        return data