from rest_framework.routers import DefaultRouter

import api.views.order_food as views

router= DefaultRouter()
router.register("order_food", views.OrderFoodModelViewSet)

urlpatterns = router.urls