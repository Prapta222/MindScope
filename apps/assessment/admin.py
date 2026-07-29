from django.contrib import admin

from .models import (
    Assessment,
    Question,
    Choice,
    Result
)


class ChoiceInline(admin.TabularInline):

    model = Choice

    extra = 4


class QuestionInline(admin.StackedInline):

    model = Question

    extra = 1


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "created_at"
    )

    inlines = [
        QuestionInline
    ]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):

    list_display = (
        "text",
        "assessment"
    )

    inlines = [
        ChoiceInline
    ]




@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "assessment",
        "score",
        "created_at"
    )

    list_filter = (
        "assessment",
    )

    search_fields = (
        "user__username",
        "assessment__title",
    )