document.addEventListener("DOMContentLoaded", function () {


    function loadChart(id, type, chartData, label) {


        const canvas = document.getElementById(id);


        if (!canvas || !chartData) {
            return;
        }



        new Chart(canvas, {

            type: type,


            data: {


                labels: chartData.labels,


                datasets: [

                    {

                        label: label,

                        data: chartData.data,

                        fill: false,

                        tension: 0.3

                    }

                ]

            },


            options: {

                responsive: true,

                maintainAspectRatio: false,


                plugins: {

                    legend: {

                        display: true

                    }

                }

            }


        });


    }






    loadChart(

        "assessmentChart",

        "line",

        dashboardData.assessment,

        "Assessment Score"

    );





    loadChart(

        "moodChart",

        "line",

        dashboardData.mood,

        "Mood"

    );





    loadChart(

        "stressChart",

        "bar",

        dashboardData.stress,

        "Stress Level"

    );





    loadChart(

        "energyChart",

        "line",

        dashboardData.energy,

        "Energy Level"

    );





    loadChart(

        "sleepChart",

        "bar",

        dashboardData.sleep,

        "Sleep Hours"

    );





    loadChart(

        "waterChart",

        "bar",

        dashboardData.water,

        "Water Intake"

    );





    loadChart(

        "habitChart",

        "line",

        dashboardData.habit,

        "Habit Completion"

    );





    loadChart(

        "journalChart",

        "bar",

        dashboardData.journal,

        "Journal Activity"

    );





    loadChart(

        "reactionChart",

        "line",

        dashboardData.reaction,

        "Reaction Time"

    );





    loadChart(

        "memoryChart",

        "line",

        dashboardData.memory,

        "Memory Score"

    );



});