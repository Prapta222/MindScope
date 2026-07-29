from datetime import date

from django.shortcuts import render, redirect

from django.contrib.auth.decorators import login_required

from .forms import CheckInForm

from .models import DailyCheckIn


@login_required
def home(request):

    today = date.today()

    checkin = DailyCheckIn.objects.filter(

        user=request.user,

        created=today

    ).first()

    if request.method == "POST":

        if checkin:

            form = CheckInForm(

                request.POST,

                instance=checkin

            )

        else:

            form = CheckInForm(

                request.POST

            )

        if form.is_valid():

            obj = form.save(commit=False)

            obj.user = request.user

            obj.save()

            return redirect("dashboard")

    else:

        if checkin:

            form = CheckInForm(

                instance=checkin

            )

        else:

            form = CheckInForm()

    recent = DailyCheckIn.objects.filter(

        user=request.user

    )[:5]

    total = DailyCheckIn.objects.filter(

        user=request.user

    ).count()

    return render(

        request,

        "checkin/checkin.html",

        {

            "form": form,

            "recent": recent,

            "total": total,

            "today": checkin,

        }

    )
@login_required
def history(request):

    checkins = DailyCheckIn.objects.filter(

        user=request.user

    ).order_by(

        "-created"

    )

    return render(

        request,

        "checkin/history.html",

        {

            "checkins":checkins

        }

    )