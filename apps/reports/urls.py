from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.report_dashboard,
        name="reports"
    ),

    path(
        "weekly/",
        views.weekly_report,
        name="weekly_report"
    ),

    path(
        "monthly/",
        views.monthly_report,
        name="monthly_report"
    ),

    path(
        "details/",
        views.report_details,
        name="report_details"
    ),

]