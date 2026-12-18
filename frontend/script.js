const form = document.querySelector("#estimate");
const result = document.querySelector("output");
fetch("/health").then(r => r.json()).then(data => {
  document.querySelector("#version").textContent = "v" + data.version;
});
form.onsubmit = async event => {
  event.preventDefault();
  const data = new FormData(form);
  const area = Number(data.get("area"));
  const bedrooms = Number(data.get("bedrooms"));
  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({area, bedrooms})
    });
    if (response.status === 401) throw Error("Please sign in again.");
    if (!response.ok) throw Error("Check your inputs and try again.");
    const {price} = await response.json();
    result.textContent = "₹" + price.toLocaleString("en-IN");
  } catch (error) {
    result.textContent = error.message;
  }
};
