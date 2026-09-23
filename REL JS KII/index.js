console.log("Hello, World!");
 // Khai báo biến (var, let, const)

 var userName = "Nguyễn Tấn Phong";
 console.log(userName);
 // var: Từ khóa dùng để khai báo biến => Sự khác nhau giữa var, let, const,
 // userName: Tên biến
 // "Nguyễn Tấn Phong": Giá trị của biến

 // Kiểu dữ liệu: String, Number, Boolean, null, Array, NaN, Undefined
 let email = 'nguyentanphong@example.com';
 let age = 20;
 let isStudent = true;
 let address = null;
 let user = undefined;
//  console.log(email);
//  console.log(age);
//  console.log(isStudent);
//  console.log(address);
//  console.log(user);

 // cách nhập xuất dữ liệu
//  const input = prompt("Nhập tên của bạn: ");

 // Hiển thị dữ liệu ra màn hình
//  console.log("Giá trị vừa nhập là: ", input);

 // Ép kiểu dữ liệu
 // kiểm tra kiểu dữ liệu biến trên
 console.log("Kiểu dữ liệu của biến userName là: ", typeof age );
 console.log("Kiểu dữ liệu của biến email là: ", typeof email );

 const quantity = 123;

 console.log("Kiểu dữ liệu của biến quantity là: ", quantity);
 // ép kiểu dữ liệu từ String sang Number
 console.log(
    "Kiểu dữ liệu của biến quantity sau khi ép kiểu là: ", 
    typeof quantity.toString(),
 );

 // template string
 // const result = "Tôi tên là " + userName + " và tôi " + age + " tuổi";   
 const result = `Tôi tên là ${userName} và tôi ${age} tuổi`;
 console.log(result);

 // const str = "Xin chào các bạn" + 