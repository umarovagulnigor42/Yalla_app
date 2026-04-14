# from rest_framework.generics import (
#     ListAPIView, CreateAPIView, UpdateAPIView, RetrieveAPIView, DestroyAPIView
# )

# import api.serializers.table as serializer
# from main.models import models as models

from rest_framework.viewsets import ModelViewSet

from main.models import models as models
from api.serializers.table import TableSerializer

class TableModelViewSet(ModelViewSet):
    queryset = models.Table.objects.all()
    serializer_class= TableSerializer

# class ContactListView(ListAPIView):
#     queryset = models.Table.objects.all() 
#     serializer_class = serializer.TableSerializer 


# class ContcatCreateView(CreateAPIView):
#     queryset = models.Table.objects.all()
#     serializer_class= serializer.TableSerializer  

# class ContactRetRieveView(RetrieveAPIView):
#     queryset = models.Table.objects.all()
#     serializer_class= serializer.TableSerializer

# class ContactUpdateView(UpdateAPIView):
#     queryset = models.Table.objects.all()
#     serializer_class= serializer.TableSerializer

# class ContactDeleteView(DestroyAPIView):
#     queryset = models.Table.objects.all()
#     serializer_class= serializer.TableSerializer