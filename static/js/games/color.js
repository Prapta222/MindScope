const colors=[
"Red",
"Blue",
"Green",
"Yellow",
"Purple",
"Orange"
];

const word=document.getElementById("word");
const buttons=document.getElementById("buttons");
const scoreText=document.getElementById("score");
const timer=document.getElementById("timer");
const startBtn=document.getElementById("startBtn");

let score=0;
let time=30;
let answer="";
let game;

function shuffle(){

buttons.innerHTML="";

let arr=[...colors];

arr.sort(()=>Math.random()-0.5);

arr.forEach(c=>{

let btn=document.createElement("button");

btn.className="color-btn";

btn.innerText=c;

btn.onclick=()=>check(c);

buttons.appendChild(btn);

});

}

function nextRound(){

let text=
colors[Math.floor(Math.random()*colors.length)];

answer=
colors[Math.floor(Math.random()*colors.length)];

word.innerText=text;

word.style.color=answer.toLowerCase();

}

function check(c){

if(time<=0)return;

if(c===answer){

score++;

}

scoreText.innerText="Score : "+score;

nextRound();

}

startBtn.onclick=function(){

score=0;

time=30;

scoreText.innerText="Score : 0";

shuffle();

nextRound();

clearInterval(game);

game=setInterval(function(){

time--;

timer.innerText=time;

if(time<=0){

clearInterval(game);

saveResult();

}

},1000);

};

function saveResult(){

fetch("/games/api/save/",{

method:"POST",

headers:{
"Content-Type":"application/json",
"X-CSRFToken":getCookie("csrftoken")
},

body:JSON.stringify({

game_name:"Color Match",

score:score,

accuracy:score*5,

reaction_time:0,

mistakes:0

})

})

.then(r=>r.json())
.then(d=>{

alert("Game Finished");

});

}

function getCookie(name){

let cookieValue=null;

if(document.cookie){

const cookies=document.cookie.split(";");

for(let cookie of cookies){

cookie=cookie.trim();

if(cookie.startsWith(name+"=")){

cookieValue=decodeURIComponent(cookie.substring(name.length+1));

}

}

}

return cookieValue;

}