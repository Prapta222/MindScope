const numberBox=document.getElementById("numberBox");

const answer=document.getElementById("answer");

const answerArea=document.getElementById("answerArea");

const submit=document.getElementById("submitBtn");

const message=document.getElementById("message");

const restart=document.getElementById("restart");

const levelBox=document.getElementById("level");

let level=1;

let number="";

let mistakes=0;

startRound();

function randomNumber(length){

let n="";

for(let i=0;i<length;i++){

n+=Math.floor(Math.random()*10);

}

return n;

}

function startRound(){

answer.value="";

answerArea.style.display="none";

number=randomNumber(level+2);

numberBox.innerHTML=number;

levelBox.innerHTML=level;

setTimeout(function(){

numberBox.innerHTML="???";

answerArea.style.display="block";

answer.focus();

},3000);

}
submit.onclick=function(){

if(answer.value===number){

message.innerHTML="Correct";

level++;

setTimeout(function(){

message.innerHTML="";

startRound();

},1000);

}

else{

mistakes++;

finishGame();

}

}
restart.onclick=function(){

location.reload();

}
function finishGame(){

numberBox.innerHTML=number;

answerArea.style.display="none";

message.innerHTML=

`
<h2>Game Over</h2>

<p>Correct Level : ${level}</p>

<p>Your Answer : ${answer.value}</p>

<p>Correct Number : ${number}</p>
`;

restart.style.display="inline-block";

saveResult();

}
function saveResult(){

fetch("/games/save-number/",{

method:"POST",

headers:{

"Content-Type":"application/json",

"X-CSRFToken":csrftoken

},

body:JSON.stringify({

score:level*10,

accuracy:100,

mistakes:mistakes

})

});

}