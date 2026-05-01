async function predict() {

  const data = {
    N: Number(document.getElementById("N").value),
    P: Number(document.getElementById("P").value),
    K: Number(document.getElementById("K").value),
    temperature: Number(document.getElementById("temp").value),
    humidity: Number(document.getElementById("humidity").value),
    ph: Number(document.getElementById("ph").value),
    rainfall: Number(document.getElementById("rainfall").value)
  };

  const response = await fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  });

  const result = await response.json();

  document.getElementById("resultCard").style.display = "block";

  document.getElementById("bestCrop").innerText =
    "Best Crop: " + result.best_crop;

  const list = document.getElementById("topCrops");
  list.innerHTML = "";

  result.top_crops.forEach(crop => {
    const li = document.createElement("li");
    li.innerText = `${crop[0]} (score: ${crop[1]})`;
    list.appendChild(li);
  });
}