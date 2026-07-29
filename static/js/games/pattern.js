const boxes=document.querySelectorAll(".box");

const levelBox=document.getElementById("level");

const message=document.getElementById("message");

const restart=document.getElementById("restart");

let colors=["green","red","yellow","blue"];

let sequence=[];

let player=[];

let level=1;

let mistakes=0;

let playing=false;

nextRound();
function nextRound(){

player=[];

levelBox.innerHTML=level;

sequence.push(

colors[Math.floor(Math.random()*4)]

);

playSequence();

}
function playSequence(){

playing=true;

let i=0;

const interval=setInterval(function(){

const color=sequence[i];

const box=document.querySelector(

'[data-color="'+color+'"]'

);

box.classList.add("active");

setTimeout(function(){

box.classList.remove("active");

},400);

i++;

if(i>=sequence.length){

clearInterval(interval);

playing=false;

}

},700);

}
boxes.forEach(function(box){

box.onclick=function(){

if(playing)return;

const color=this.dataset.color;

player.push(color);

checkAnswer();

}

});
function checkAnswer(){

let index=player.length-1;

if(player[index]!==sequence[index]){

mistakes++;

finishGame();

return;

}

if(player.length===sequence.length){

level++;

setTimeout(function(){

nextRound();

},700);

}

}
restart.onclick=function(){

location.reload();

}
function finishGame(){

message.innerHTML=

`
<h2>Game Over</h2>

<p>Level : ${level}</p>

`;

restart.style.display="inline-block";

saveResult();

}
function saveResult(){

fetch("/games/save-pattern/",{

method:"POST",

headers:{

"Content-Type":"application/json",

"X-CSRFToken":csrftoken

},

body:JSON.stringify({

score:level*15,

accuracy:100,

mistakes:mistakes

})

});

}