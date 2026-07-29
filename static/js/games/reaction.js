const box=document.getElementById("reactionBox");

const result=document.getElementById("result");

const restart=document.getElementById("restart");

const instruction=document.getElementById("instruction");

let startTime;

let waiting=false;

let finished=false;

box.onclick=function(){

if(finished){

return;

}

if(!waiting){

instruction.innerText="Wait for Green...";

box.style.background="red";

box.innerText="WAIT";

waiting=true;

let delay=Math.random()*3000+2000;

setTimeout(startGame,delay);

}

else{

let end=Date.now();

let reaction=end-startTime;

finished=true;

waiting=false;

box.style.background="#2196f3";

box.innerText="DONE";

result.innerHTML=

"Reaction Time : <b>"+reaction+" ms</b>";

restart.style.display="inline-block";

saveResult(reaction);

}

}

function startGame(){

box.style.background="green";

box.innerText="CLICK";

instruction.innerText="CLICK NOW!";

startTime=Date.now();

}

restart.onclick=function(){

location.reload();

}
function saveResult(time){

fetch("/games/save-memory/",{

method:"POST",

headers:{

"Content-Type":"application/json",

"X-CSRFToken":csrftoken

},

body:JSON.stringify({

score:100,

accuracy:100,

mistakes:0,

time:time

})

});

}