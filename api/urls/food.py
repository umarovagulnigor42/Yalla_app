from django.urls import path

import api.views.food as views

urlpatterns =[
    path("foods", views.FoodListView.as_view()),
    path("foods/", views.FoodCreateView.as_view()),
    path("foods/<int:pk>", views.FoodRetRieveView.as_view()),
    path("foods/<int:pk>/", views.FoodUpdateView.as_view()),
    path("foods/delete/<int:pk>/", views.FoodDeleteView.as_view())
]