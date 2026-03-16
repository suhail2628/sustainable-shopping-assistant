<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sustainable Shopping Assistant</title>
<style>
body{font-family:Arial, sans-serif;background:#f4f7f6;margin:0;padding:0}
header{background:#2e7d32;color:white;padding:20px;text-align:center}
.container{padding:20px;max-width:600px;margin:auto}
.card{background:white;padding:20px;border-radius:10px;box-shadow:0 4px 10px rgba(0,0,0,0.1);margin-top:20px}
button{background:#2e7d32;color:white;border:none;padding:10px 15px;border-radius:5px;cursor:pointer}
.score{font-size:24px;font-weight:bold;margin-top:10px}
.suggestion{margin-top:10px;color:#2e7d32}
</style>
</head>
<body>
<header>
<h1>Sustainable Shopping Assistant</h1>
<p>Scan products and discover eco-friendly alternatives</p>
</header>

<div class="container">
<div class="card">
<h3>Enter Product Name</h3>
<input type="text" id="product" placeholder="Example: Plastic Water Bottle" style="width:100%;padding:8px;margin-top:10px">
<br><br>
<button onclick="analyzeProduct()">Analyze Sustainability</button>

<div id="result" style="margin-top:20px"></div>
</div>
</div>

<script>
function analyzeProduct(){
const product=document.getElementById('product').value.toLowerCase();
let score=7;
let suggestion="This product is moderately sustainable.";

if(product.includes("plastic")){
score=3;
suggestion="Try reusable bottles or glass containers.";
}
else if(product.includes("organic")){
score=9;
suggestion="Great choice! Organic products are eco-friendly.";
}

const result=document.getElementById('result');
result.innerHTML=`<div class='score'>Sustainability Score: ${score}/10</div>
<div class='suggestion'>Suggestion: ${suggestion}</div>`;
}
</script>

</body>
</html>