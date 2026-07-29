from django.shortcuts import render, redirect, get_object_or_404
from .models import Journal
from .forms import JournalForm

from django.contrib.auth.decorators import login_required
from django.db.models import Q
@login_required

def journal_home(request):

    journals = Journal.objects.filter(
        user=request.user
    ).order_by(
        "-created_at"
    )
    total_entries = journals.count()

    average_stress = 0

    average_sleep = 0

    if total_entries > 0:

        average_stress = round(

        sum(j.stress_level for j in journals) / total_entries,

        2

        )

        average_sleep = round(

        sum(float(j.sleep_hours) for j in journals) / total_entries,

        2

        )


    search = request.GET.get("search")


    if search:

        journals = journals.filter(

        Q(title__icontains=search) |

        Q(content__icontains=search) |

        Q(tags__icontains=search)

)


    return render(
        request,
        "journal/home.html",
        {
            "journals": journals,

            "total_entries": total_entries,

            "average_stress": average_stress,

            "average_sleep": average_sleep,
        }
    )


@login_required
def add_journal(request):

    if request.method == "POST":

        form = JournalForm(request.POST)

        if form.is_valid():

            journal = form.save(commit=False)

            journal.user = request.user

            journal.save()

            return redirect("journal")


    else:

        form = JournalForm()


    return render(
        request,
        "journal/add.html",
        {
            "form":form
        }
    )

@login_required

def edit_journal(request,id):

    journal = get_object_or_404(
    Journal,
    id=id,
    user=request.user
    )


    form = JournalForm(
        request.POST or None,
        instance=journal
    )


    if form.is_valid():

        form.save()

        return redirect("journal")


    return render(
        request,
        "journal/edit.html",
        {
            "form":form
        }
    )

@login_required

def delete_journal(request,id):

    journal = get_object_or_404(
    Journal,
    id=id,
    user=request.user
    )


    journal.delete()


    return redirect("journal")

@login_required
def journal_detail(request,id):

    journal = get_object_or_404(

        Journal,

        id=id,

        user=request.user

    )

    return render(

        request,

        "journal/detail.html",

        {

            "journal":journal

        }

    )