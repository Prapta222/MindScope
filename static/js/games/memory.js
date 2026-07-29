
const icons=[
"🍎",
"🍌",
"🍇",
"🍒",
"🍎",
"🍌",
"🍇",
"🍒"
]

const board = document.getElementById("game-board");
const movesBox = document.getElementById("moves");
const matchesBox = document.getElementById("matches");
const timerBox = document.getElementById("timer");
const resultBox = document.getElementById("result-box");

let first=null

let second=null

let lock=false

let moves=0

let matches=0

let mistakes=0

let seconds=0

let timer


function shuffle(array){

for(let i=array.length-1;i>0;i--){

  let j=Math.floor(Math.random()*(i+1))

  let temp = array[i];
  array[i] = array[j];
  array[j] = temp;

}

}


function startGame(){

clearInterval(timer)

seconds=0

moves=0

matches=0

mistakes=0

first=null

second=null

lock=false

document.getElementById("timer").innerHTML=0

document.getElementById("moves").innerHTML=0

document.getElementById("matches").innerHTML=0

let cards = [...icons];

shuffle(cards);

board.innerHTML="";

document.getElementById("result-box").style.display="none";

timer=setInterval(function(){

seconds++;

document.getElementById("timer").innerHTML=seconds;

},1000);

cards.forEach(function(icon){

let card=document.createElement("div");

card.className="card-box"

card.dataset.icon=icon

card.textContent="?"

card.onclick=function(){

flip(card)

}

board.appendChild(card)

})

}


function flip(card){

if(lock) return

if(card.classList.contains("done")) return

if(card===first) return

card.textContent=card.dataset.icon

card.classList.add("open")

if(first==null){

first=card

return

}

second=card

moves++

document.getElementById("moves").innerHTML=moves

if(first.dataset.icon===second.dataset.icon){

first.classList.remove("open")

second.classList.remove("open")

first.classList.add("done")

second.classList.add("done")

first=null

second=null

matches++

document.getElementById("matches").innerHTML=matches

if(matches==4){

clearInterval(timer)

finishGame()

}

}

else{
mistakes++

lock=true

setTimeout(function(){

first.textContent="?";

second.textContent="?";

first.classList.remove("open")

second.classList.remove("open")

first=null

second=null

lock=false

},700)

}

}

startGame()

function finishGame(){

let score=Math.max(
0,
1000-(moves*20)-(seconds*5)
)

let accuracy = 100

if(moves>0){

accuracy=Math.round(
((moves-mistakes)/moves)*100
)

}

document.getElementById("final-score").innerHTML=
"Score : "+score

document.getElementById("final-moves").innerHTML=
"Moves : "+moves

document.getElementById("final-time").innerHTML=
"Time : "+seconds+" sec"

document.getElementById("result-box").style.display="block"

}