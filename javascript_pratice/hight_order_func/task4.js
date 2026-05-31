// Given:

// let users = [
//   { name: "Rehana", age: 20 },
//   { name: "Aisha", age: 17 },
//   { name: "John", age: 25 }
// ];

// 👉 Use filter() to get users age >= 18
// 👉 Then use map() to return only their names

// Expected:

// ["Rehana", "John"]

let users = [
  { name: "Rehana", age: 20 },
  { name: "Aisha", age: 17 },
  { name: "John", age: 25 }
];

let filtered_user=users.filter(user=>user.age>18)

let result= filtered_user.map(user=>user.name)

console.log(result)