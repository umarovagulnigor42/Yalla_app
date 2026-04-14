from rest_framework.viewsets import ModelViewSet

from main.models import models as models
from api.serializers.category import CategorySerializer

class CategoryModelViewSet(ModelViewSet):
    queryset = models.Category.objects.all()
    serializer_class= CategorySerializer