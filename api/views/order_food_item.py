import api.serializers.order_food_item as serializer
from main.models import models as models
from rest_framework.viewsets import ModelViewSet

import api.serializers as serializer
class OrderFoodItemModelViewSet(ModelViewSet):
    queryset = models.Order_food_item.objects.all()
    serializer_class=serializer.OrderFoodItemSerializer


# class OrderFoodItemListView(ListAPIView):
#     queryset = models.Order_food_item.objects.all() 
#     serializer_class = serializer.OrderFoodItemSerializer 


# class OrderFoodItemCreateView(CreateAPIView):
#     queryset = models.Order_food_item.objects.all()
#     serializer_class= serializer.OrderFoodItemSerializer  

# class ContactRetRieveView(RetrieveAPIView):
#     queryset = models.Order_food_item.objects.all()
#     serializer_class= serializer.OrderFoodItemSerializer

# class OrderFoodItemUpdateView(UpdateAPIView):
#     queryset = models.OrderFoodItem.objects.all()
#     serializer_class= serializer.OrderFoodItemSerializer

# class OrderFoodItemDeleteView(DestroyAPIView):
#     queryset = models.Order_food_item.objects.all()
#     serializer_class= serializer.OrderFoodItemSerializer