from rest_framework import serializers

from main.models import models as models

class OrderTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Order_table
        fields = "__all__"

    def to_representation(self, instance):
        data =  super().to_representation(instance)
        data["created_at"] = instance.created_at.strftime("%Y-%m-%d %H:%M")
        return data