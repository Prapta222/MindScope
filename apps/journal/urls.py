from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.journal_home,
        name="journal"
    ),


    path(
        "add/",
        views.add_journal,
        name="add_journal"
    ),


    path(
        "edit/<int:id>/",
        views.edit_journal,
        name="edit_journal"
    ),


    path(
        "delete/<int:id>/",
        views.delete_journal,
        name="delete_journal"
    ),
    path(

    "detail/<int:id>/",

    views.journal_detail,

    name="journal_detail"

    ),

]