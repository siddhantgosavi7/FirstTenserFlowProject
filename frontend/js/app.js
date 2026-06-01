const API_URL = (window.API_URL || "").replace(/\/$/, "");

if (!API_URL || API_URL.includes("YOUR-RENDER-SERVICE")) {
  console.warn("Set window.API_URL in js/config.js to your Render backend URL.");
}

const fileInput = document.getElementById("fileInput");
const browseBtn = document.getElementById("browseBtn");
const dropZone = document.getElementById("dropZone");
const placeholder = document.getElementById("placeholder");
const preview = document.getElementById("preview");
const predictBtn = document.getElementById("predictBtn");
const clearBtn = document.getElementById("clearBtn");
const loading = document.getElementById("loading");
const errorBox = document.getElementById("error");
const results = document.getElementById("results");
const resultBanner = document.getElementById("resultBanner");
const confidenceText = document.getElementById("confidenceText");
const scoresList = document.getElementById("scoresList");

let selectedFile = null;

function hide(el) {
  el.classList.add("hidden");
}
function show(el) {
  el.classList.remove("hidden");
}

function setError(msg) {
  if (msg) {
    errorBox.textContent = msg;
    show(errorBox);
  } else {
    hide(errorBox);
  }
}

function setFile(file) {
  if (!file || !file.type.startsWith("image/")) {
    setError("Please choose a valid image file.");
    return;
  }
  selectedFile = file;
  setError("");
  hide(results);

  const url = URL.createObjectURL(file);
  preview.src = url;
  preview.onload = () => URL.revokeObjectURL(url);
  hide(placeholder);
  show(preview);
  predictBtn.disabled = false;
  clearBtn.disabled = false;
}

browseBtn.addEventListener("click", () => fileInput.click());
fileInput.addEventListener("change", (e) => {
  if (e.target.files[0]) setFile(e.target.files[0]);
});

dropZone.addEventListener("dragover", (e) => {
  e.preventDefault();
  dropZone.classList.add("dragover");
});
dropZone.addEventListener("dragleave", () => dropZone.classList.remove("dragover"));
dropZone.addEventListener("drop", (e) => {
  e.preventDefault();
  dropZone.classList.remove("dragover");
  if (e.dataTransfer.files[0]) setFile(e.dataTransfer.files[0]);
});

clearBtn.addEventListener("click", () => {
  selectedFile = null;
  fileInput.value = "";
  preview.src = "";
  hide(preview);
  show(placeholder);
  hide(results);
  setError("");
  predictBtn.disabled = true;
  clearBtn.disabled = true;
});

predictBtn.addEventListener("click", async () => {
  if (!selectedFile) return;

  if (!API_URL || API_URL.includes("YOUR-RENDER-SERVICE")) {
    setError("Backend URL not configured. Edit frontend/js/config.js with your Render URL.");
    return;
  }

  setError("");
  hide(results);
  show(loading);
  predictBtn.disabled = true;

  const form = new FormData();
  form.append("image", selectedFile);

  try {
    const res = await fetch(`${API_URL}/predict`, { method: "POST", body: form });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Request failed");

    renderScores(data.scores || []);

    if (data.uncertain) {
      resultBanner.className = "result-banner uncertain";
      resultBanner.textContent = data.message;
      confidenceText.textContent = `Confidence: ${data.confidence_percent}%`;
    } else {
      const healthy = data.is_healthy;
      resultBanner.className = "result-banner " + (healthy ? "healthy" : "diseased");
      resultBanner.textContent = `Disease: ${data.disease}`;
      confidenceText.textContent =
        `Confidence: ${data.confidence_percent}% · Status: ${data.status}`;
    }
    show(results);
  } catch (err) {
    setError(err.message || "Could not reach the API. Check config.js and Render service status.");
  } finally {
    hide(loading);
    predictBtn.disabled = false;
  }
});

function renderScores(scores) {
  scoresList.innerHTML = "";
  const max = Math.max(...scores.map((s) => s.percent), 1);
  scores
    .sort((a, b) => b.percent - a.percent)
    .forEach((s) => {
      const li = document.createElement("li");
      li.innerHTML = `
        <span class="label">${s.class}</span>
        <div class="bar-track"><div class="bar-fill" style="width:${(s.percent / max) * 100}%"></div></div>
        <span class="pct">${s.percent}%</span>`;
      scoresList.appendChild(li);
    });
}
