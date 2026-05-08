function predict(){
fetch("http://localhost:8080/predict",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify([63,1,3,145,233,1,0,150,0,2,3])
})
.then(res=>res.json())
.then(data=>alert(data.result))
}