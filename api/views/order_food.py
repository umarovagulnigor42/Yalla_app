from rest_framework.viewsets import ModelViewSet

from main.models import models as models
from api.serializers.order_food import OrderFoodSerializer

class OrderFoodModelViewSet(ModelViewSet):
    queryset = models.Table.objects.all()
    serializer_class= OrderFoodSerializer

# class OrderFoodItemListView(ListAPIView):
#     queryset = models.Order_food.objects.all() 
#     serializer_class = serializer.OrderFoodSerializer 


# class OrderFoodItemCreateView(CreateAPIView):
#     queryset = models.Order_food.objects.all()
#     serializer_class= serializer.OrderFoodSerializer  

# class OrderFoodItemRetRieveView(RetrieveAPIView):
#     queryset = models.Order_food.objects.all()
#     serializer_class= serializer.OrderFoodSerializer

# class OrderFoodItemUpdateView(UpdateAPIView):
#     queryset = models.Order_food.objects.all()
#     serializer_class= serializer.OrderFoodSerializer

# class OrderFoodItemDeleteView(DestroyAPIView):
#     queryset = models.Order_food.objects.all()
#     serializer_class= serializer.OrderFoodSerializer