const levels = [

{
    animal:"Panda",
    image:"https://as1.ftcdn.net/v2/jpg/05/82/13/60/1000_F_582136043_2qYtmDCvDUQpGHLBx1VLqyHWo3kcd9uv.jpg",
    options:["Fox","Panda","Tiger"]
},

{
    animal:"Tiger",
    image:"https://png.pngtree.com/png-vector/20240724/ourlarge/pngtree-chibi-adorable-animal-png-image_12855388.png",
    options:["Tiger","Elephant","Giraffe"]
},

{
    animal:"Elephant",
    image:"https://cdn.pixabay.com/photo/2017/09/25/13/12/elephant-2785051_1280.jpg",
    options:["Elephant","Monkey","Zebra"]
}

];

let currentLevel = 0;

function loadLevel(){

    document.getElementById("animal-image").src =
    levels[currentLevel].image;

    const buttons =
    document.querySelectorAll(".buttons button");

    buttons[0].innerHTML =
    levels[currentLevel].options[0];

    buttons[1].innerHTML =
    levels[currentLevel].options[1];

    buttons[2].innerHTML =
    levels[currentLevel].options[2];
}

function checkAnswer(answer){

    if(answer === levels[currentLevel].animal){

        document.getElementById("result").innerHTML =
        "Correct! ⭐";

        currentLevel++;

        if(currentLevel < levels.length){

            setTimeout(() => {

                loadLevel();

                document.getElementById("result").innerHTML = "";

            },1000);

        }

    }

    else{

        document.getElementById("result").innerHTML =
        "Wrong Answer";
    }
}

loadLevel();