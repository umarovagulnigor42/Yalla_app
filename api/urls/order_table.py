from rest_framework.routers import DefaultRouter

import api.views.order_table as views

router= DefaultRouter()
router.register("order_table", views.OrderTableModelViewSet)

urlpatterns = router.urls