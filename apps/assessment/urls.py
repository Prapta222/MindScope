from django.urls import path
from . import views


urlpatterns=[


    path(
        "",
        views.assessment_list,
        name="assessment_list"
    ),


    path(
        "<int:id>/",
        views.take_assessment,
        name="take_assessment"
    ),
   
    path(
    "result/",
    views.assessment_result,
    name="assessment_result"
    ),
    
    path(

        "history/",

        views.assessment_history,

        name="assessment_history"

    ),

]