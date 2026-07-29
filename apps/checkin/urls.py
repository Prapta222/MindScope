from django.urls import path

from . import views


urlpatterns = [

    path(

        "",

        views.home,

        name="checkin"

    ),

    path(

        "history/",

        views.history,

        name="checkin_history"

    ),

]