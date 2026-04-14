from rest_framework.viewsets import ModelViewSet

from main.models import models as models
from api.serializers.order_table import OrderTableSerializer

class OrderTableModelViewSet(ModelViewSet):
    queryset = models.Table.objects.all()
    serializer_class= OrderTableSerializer

# class OrderTableListView(ListAPIView):
#     queryset = models.Order_table.objects.all() 
#     serializer_class = serializer.OrderTableSerializer 


# class OrderTableCreateView(CreateAPIView):
#     queryset = models.Order_table.objects.all()
#     serializer_class= serializer.OrderTableSerializer  

# class OrderTableRetRieveView(RetrieveAPIView):
#     queryset = models.Order_table.objects.all()
#     serializer_class= serializer.OrderTableSerializer

# class OrderTableUpdateView(UpdateAPIView):
#     queryset = models.Order_table.objects.all()
#     serializer_class= serializer.OrderTableSerializer

# class OrderTableDeleteView(DestroyAPIView):
#     queryset = models.Order_table.objects.all()
#     serializer_class= serializer.OrderTableSerializer