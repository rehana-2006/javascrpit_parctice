const cars=["BMW","Volvo","saab","ford"];

let text="";
for (let i=0;i<cars.length; i++){
    text+=cars[i]+" ";
}

console.log(text)

for (let i=0; i<6; i++){
    console.log(i)
}


// do while
text="";
let i=0;
do{
    text+="The number is "+ i;
    i++;
} while (i<10);

console.log(text)