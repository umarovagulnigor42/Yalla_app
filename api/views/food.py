from rest_framework.generics import (
    ListAPIView, CreateAPIView, UpdateAPIView, RetrieveAPIView, DestroyAPIView
)

import api.serializers.food as serializer
from main.models import models as models

class FoodListView(ListAPIView):
    queryset = models.Food.objects.all() 
    serializer_class = serializer.FoodSerializer 


class FoodCreateView(CreateAPIView):
    queryset = models.Food.objects.all()
    serializer_class= serializer.FoodSerializer  

class FoodRetRieveView(RetrieveAPIView):
    queryset = models.Food.objects.all()
    serializer_class= serializer.FoodSerializer

class FoodUpdateView(UpdateAPIView):
    queryset = models.Food.objects.all()
    serializer_class= serializer.FoodSerializer

class FoodDeleteView(DestroyAPIView):
    queryset = models.Food.objects.all()
    serializer_class= serializer.FoodSerializer