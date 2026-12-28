from django.urls import path
from .views import shoe_list, shoe_detail

urlpatterns =[
    path("shoes/", shoe_list, name="shoe-list"),
    path("shoes/<int:pk>/", shoe_detail, name="shoe-detail",)
]