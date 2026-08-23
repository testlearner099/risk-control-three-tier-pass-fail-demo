async function loadHealth() {
  const response = await fetch("http://localhost:8000/health");
  const data = await response.json();
  document.getElementById("status").textContent = `Backend status: ${data.status}`;
}
loadHealth().catch(() => {
  document.getElementById("status").textContent = "Backend unavailable";
});
