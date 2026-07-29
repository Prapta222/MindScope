const textarea=document.getElementById("id_content");

const counter=document.getElementById("counter");

if(textarea){

textarea.addEventListener("input",function(){

counter.innerText=

textarea.value.length+" characters";

});

}