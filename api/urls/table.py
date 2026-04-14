from rest_framework.routers import DefaultRouter

import api.views.table as views

router= DefaultRouter()
router.register("table", views.TableModelViewSet)

urlpatterns = router.urls