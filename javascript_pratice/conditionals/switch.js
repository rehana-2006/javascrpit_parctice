let day;
let date=new Date().getDay();

switch (date){
    case 0:
        day="monday";
        break;
    case 1:
        day="tuesday";
        break;
    case 2:
        day="wednesday";
        break;
    case 3:
        day="thursday";
        break;
    case 4:
        day="friday";
        break;
    case 5:
        day="saturday";
        break;
    case 6:
        day="sunday"
    default:
        day="invalid"
}

console.log(day)


let x=0;
switch(x){
    case 0:
        text ="OFF";
        break;
    case 1:
        text="ON";
        break;
    default:
        text="No value found";
}

console.log(text)
