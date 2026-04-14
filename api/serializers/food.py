from rest_framework import serializers

from main.models import models as models

class FoodSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Food
        exclude = ("image",)

    def to_representation(self, instance):
        data =  super().to_representation(instance)
        data["added_at"] = instance.added_at.strftime("%Y-%m-%d %H:%M")
        return data