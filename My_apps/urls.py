
from django.urls import path
from . import views

urlpatterns = [
    path('',views.Home,name="home"),
    path('question/<int:question_id>/',views.detail,name="detail"),
    path('question/<int:question_id>/vote/',views.vote,name="vote"),
    path('question/<int:question_id>/results/',views.results,name="results"),
    path('create/',views.Create,name="create"),
]

