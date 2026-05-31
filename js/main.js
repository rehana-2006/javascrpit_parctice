// variable declaration

// global access
var a=10

// limited access , only used inside a block of code
let b=10

// constant 
const c=10

console.log(a,b,c)


// arrow function

let welcome = (name) =>{
    console.log(`Welcome ${name}!`)
}

welcome("rehana")

// function 2
let product = (a,b) => {
    console.log(`the product is ${a*b}`)
}

product(2,4)

let vaildation = (age)=>{
    if (age>=18 && age <=100){
        console.log("eligible")
    } else if (age<=0) {
        console.log("not eligible")
    } else{
        console.log("invalid input")
    }
}

vaildation(1500)


// callback function

let greet = ()=>{
    console.log("Finished word");
}

let add_func_arrow = (a,b,func_arg, second_func) => {
    let result =a+b

    func_arg()
    second_func()
    return (result)
}

console.log(add_func_arrow(14,9,greet,()=>{ console.log("call back function")}))



// callback loops

let marks =[100,90,80,70,40]

let pass_or_fail = (mark) => {
    if (mark >60){
        console.log("PASS");
    } else {
        console.log("FAIL");
    }
}

marks.forEach(pass_or_fail)

marks.forEach((mark,index,array) => {
    if (mark >60){
        console.log(`${array} -> ${index +1} -> ${mark} -> pass`);
    } else {
        console.log(`${array} -> ${index+1} -> ${mark} -> Fail `);
    }
})


// filter get me array of marks who scored more than 60

// filter function
let pass_marks = marks.filter( (mark) => {
  if (mark > 60) {
    return true;
  }
  else{
    return false;
  }
})

// let pass_marks = marks.filter( mark => mark > 60);
console.log(pass_marks)

let sum_marks = marks.reduce((sum,item) => sum * item, 1)
console.log(sum_marks)


const fetchData = (func_param) => {
  setTimeout(() => {
    console.log("Data fetched");
    func_param()
  },1000);
};

const displayData = () => console.log("Displaying data");

fetchData(displayData);



// let Date =(call_back) => {
//     setTimeout(() => {
//         console.log("Data fetched");
//         call_back()
//     },5000);
// };

// const newData = ()=> console.log("Welcome new member");


// Data(newData);