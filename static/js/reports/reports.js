
document.addEventListener("DOMContentLoaded",function(){

    const score=document.querySelector(".overall-score");

    if(score){

        score.style.transform="scale(.5)";
        score.style.opacity="0";

        setTimeout(function(){

            score.style.transition=".6s";
            score.style.transform="scale(1)";
            score.style.opacity="1";

        },200);

    }

    const cards=document.querySelectorAll(".report-card");

    cards.forEach(function(card,index){

        card.style.opacity="0";
        card.style.transform="translateY(20px)";

        setTimeout(function(){

            card.style.transition=".5s";
            card.style.opacity="1";
            card.style.transform="translateY(0)";

        },index*120);

    });

});

