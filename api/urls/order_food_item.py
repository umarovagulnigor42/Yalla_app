from rest_framework.routers import DefaultRouter

import api.views.order_food_item as views

router= DefaultRouter()
router.register("order_food_item", views.OrderFoodItemModelViewSet)

urlpatterns = router.urls