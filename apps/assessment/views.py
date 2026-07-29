from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Assessment, Result
from .forms import AssessmentForm
import random


@login_required
def assessment_list(request):

    assessments = Assessment.objects.all()

    return render(
        request,
        "assessment/list.html",
        {
            "assessments": assessments
        }
    )


@login_required
def take_assessment(request, id):

    assessment = get_object_or_404(
        Assessment,
        id=id
    )

    questions = list(
    assessment.questions.all()
    )


    random_questions = random.sample(
    questions,
    min(10, len(questions))
    )


    form = AssessmentForm(

    random_questions,

    request.POST or None

    ) 
    


    if request.method == "POST":

        if form.is_valid():

            total_score = 0


            for answer in form.cleaned_data.values():

                total_score += answer.score


            if total_score <= 5:

                feedback = (
                    "Excellent mental wellbeing. "
                    "You are maintaining healthy emotional habits."
                )


            elif total_score <= 10:

                feedback = (
                    "Your mental wellbeing is good. "
                    "Continue your positive routines."
                )


            elif total_score <= 15:

                feedback = (
                    "Mild stress detected. "
                    "Try relaxation exercises and maintain balance."
                )


            elif total_score <= 20:

                feedback = (
                    "Moderate stress detected. "
                    "Consider self-care activities and social support."
                )


            else:

                feedback = (
                    "High stress level detected. "
                    "Consider speaking with a mental health professional."
                )


            Result.objects.create(

                user=request.user,

                assessment=assessment,

                score=total_score,

                feedback=feedback

            )


            return redirect(
                "assessment_result"
            )


    return render(

        request,

        "assessment/take.html",

        {
            "assessment": assessment,

            "form": form
        }

    )



@login_required
def assessment_result(request):

    result = Result.objects.filter(

        user=request.user

    ).order_by(

        "-created_at"

    ).first()


    return render(

        request,

        "assessment/result.html",

        {
            "result": result
        }

    )



@login_required
def assessment_history(request):

    results = Result.objects.filter(

        user=request.user

    ).order_by(

        "-created_at"

    )


    return render(

        request,

        "assessment/history.html",

        {
            "results": results
        }

    )