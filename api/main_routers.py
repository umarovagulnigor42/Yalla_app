from django.urls import path, include

urlpatterns =[
    path("", include("api.urls.food")),
    path("", include("api.urls.category")),
    path("", include("api.urls.table")),
    path("", include("api.urls.order_table")),
    path("", include("api.urls.order_food")),
    path("", include("api.urls.order_food_item")) ,           
]