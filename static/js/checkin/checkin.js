const energy=document.getElementById("id_energy");
const stress=document.getElementById("id_stress");
const story=document.getElementById("id_story");
const emoji=document.getElementById("id_emoji");

const energyValue=document.getElementById("energyValue");
const stressValue=document.getElementById("stressValue");
const storyCount=document.getElementById("storyCount");
const emojiPreview=document.getElementById("emojiPreview");

if(energy){

    energy.addEventListener("input",function(){

        energyValue.innerText=this.value;

    });

}

if(stress){

    stress.addEventListener("input",function(){

        stressValue.innerText=this.value;

    });

}

if(story){

    story.addEventListener("input",function(){

        storyCount.innerText=this.value.length+"/20";

    });

}

if(emoji){

    emoji.addEventListener("change",function(){

        emojiPreview.innerText=this.value;

    });

}