from django.urls import path
from . import views

urlpatterns = [
    path('',views.Registration,name="Registration"),
    path("View_order/<int:customer_id>/",views.ViewOrder,name="view_order"),
    path("update/<int:customer_id>/new_update/",views.Update,name="update"),
    path("delete/",views.delete,name="delete")
]
