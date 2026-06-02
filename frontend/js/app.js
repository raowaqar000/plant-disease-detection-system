/**
 * PhytoScan — Frontend Application
 * Handles file upload, API calls, and result rendering.
 */

"use strict";

// ── Config ──────────────────────────────────────────────────────────────────
const API_BASE = "http://localhost:8000/api";
const HEALTH_POLL_MS = 5_000;

// ── DOM references ───────────────────────────────────────────────────────────
const $ = (id) => document.getElementById(id);
const dropZone      = $("drop-zone");
const fileInput     = $("file-input");
const browseBtn     = $("browse-btn");
const previewArea   = $("preview-area");
const previewImg    = $("preview-img");
const previewMeta   = $("preview-meta");
const clearBtn      = $("clear-btn");
const analyseBtn    = $("analyse-btn");
const resultsSection   = $("results-section");
const resultsLoading   = $("results-loading");
const loadingSubText   = $("loading-sub-text");
const resultsContent   = $("results-content");
const annotatedImg     = $("annotated-img");
const annotatedBadge   = $("annotated-badge");
const processingMeta   = $("processing-meta");
const predictionsList  = $("predictions-list");
const treatmentPanel   = $("treatment-panel");
const treatmentTitle   = $("treatment-title");
const treatmentTypeBadge = $("treatment-type-badge");
const symptomsList     = $("symptoms-list");
const treatmentList    = $("treatment-list");
const preventionList   = $("prevention-list");
const treatmentSymptomsCol = $("treatment-symptoms-col");
const analyseAgainBtn  = $("analyse-again-btn");
const statusDot        = $("status-dot");
const statusLabel      = $("status-label");

// ── State ────────────────────────────────────────────────────────────────────
let selectedFile  = null;
let lastResult    = null;
let healthTimer   = null;

// ── Severity helpers ─────────────────────────────────────────────────────────
const SEVERITY_RANK = { None: 0, Low: 1, Moderate: 2, High: 3, Critical: 4, Unknown: 2 };

function confClass(conf) {
  if (conf >= 0.75) return "good";
  if (conf >= 0.45) return "warn";
  return "danger";
}

function severityClass(sev) {
  const map = {
    None: "none", Low: "low", Moderate: "moderate",
    High: "high", Critical: "critical", Unknown: "unknown",
  };
  return map[sev] ?? "unknown";
}

function typeColor(type) {
  const map = {
    Fungal:           { bg: "rgba(34,197,94,0.12)",  color: "#22c55e" },
    Bacterial:        { bg: "rgba(245,158,11,0.12)", color: "#f59e0b" },
    Viral:            { bg: "rgba(239,68,68,0.12)",  color: "#ef4444" },
    "Fungal/Oomycete":{ bg: "rgba(249,115,22,0.12)", color: "#f97316" },
    Pest:             { bg: "rgba(167,139,250,0.12)",color: "#a78bfa" },
    Healthy:          { bg: "rgba(34,197,94,0.12)",  color: "#22c55e" },
    Unknown:          { bg: "rgba(107,154,126,0.12)",color: "#6b9a7e" },
  };
  return map[type] ?? map.Unknown;
}

// ── API health check ─────────────────────────────────────────────────────────
async function checkApiHealth() {
  try {
    const resp = await fetch(`${API_BASE}/health`, { signal: AbortSignal.timeout(4000) });
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    const data = await resp.json();

    if (data.model_loaded) {
      setStatus("online", "API Ready");
    } else {
      setStatus("loading", "Loading model…");
    }
  } catch {
    setStatus("offline", "API Offline");
  }
}

function setStatus(state, label) {
  statusDot.className = "badge-dot " + state;
  statusLabel.textContent = label;
}

function startHealthPolling() {
  checkApiHealth();
  healthTimer = setInterval(checkApiHealth, HEALTH_POLL_MS);
}

// ── File handling ─────────────────────────────────────────────────────────────
function handleFile(file) {
  if (!file) return;

  if (!file.type.startsWith("image/")) {
    showToast("Please select a valid image file (JPG, PNG, BMP, or WEBP).");
    return;
  }
  if (file.size > 10 * 1024 * 1024) {
    showToast("File is too large. Maximum size is 10 MB.");
    return;
  }

  selectedFile = file;

  // Show preview
  const reader = new FileReader();
  reader.onload = (e) => {
    previewImg.src = e.target.result;
    previewImg.alt = `Preview: ${file.name}`;
  };
  reader.readAsDataURL(file);

  // Metadata line
  const kb = (file.size / 1024).toFixed(1);
  const mb = (file.size / 1_048_576).toFixed(2);
  const sizeStr = file.size > 1_048_576 ? `${mb} MB` : `${kb} KB`;
  previewMeta.textContent = `${file.name}  ·  ${sizeStr}  ·  ${file.type}`;

  previewArea.hidden = false;
  dropZone.hidden = true;
  resetResults();
}

function clearSelection() {
  selectedFile = null;
  fileInput.value = "";
  previewImg.src = "";
  previewArea.hidden = true;
  dropZone.hidden = false;
  resetResults();
}

function resetResults() {
  resultsSection.hidden = true;
  resultsLoading.hidden = true;
  resultsContent.hidden = true;
  treatmentPanel.hidden = true;
  predictionsList.innerHTML = "";
  lastResult = null;
}

// ── Upload & predict ──────────────────────────────────────────────────────────
async function runAnalysis() {
  if (!selectedFile) return;

  analyseBtn.disabled = true;
  clearBtn.disabled   = true;

  // Show loading state
  resultsSection.hidden  = false;
  resultsLoading.hidden  = false;
  resultsContent.hidden  = true;
  treatmentPanel.hidden  = true;

  const loadingMessages = [
    "Preprocessing leaf image…",
    "Running YOLOv8 inference…",
    "Classifying disease patterns…",
    "Generating treatment report…",
  ];
  let msgIdx = 0;
  loadingSubText.textContent = loadingMessages[0];
  const msgTimer = setInterval(() => {
    msgIdx = (msgIdx + 1) % loadingMessages.length;
    loadingSubText.textContent = loadingMessages[msgIdx];
  }, 1800);

  resultsSection.scrollIntoView({ behavior: "smooth", block: "start" });

  try {
    const formData = new FormData();
    formData.append("file", selectedFile);

    const resp = await fetch(`${API_BASE}/predict`, {
      method: "POST",
      body: formData,
      signal: AbortSignal.timeout(60_000),
    });

    clearInterval(msgTimer);

    if (!resp.ok) {
      let detail = `Server error (${resp.status})`;
      try {
        const err = await resp.json();
        detail = err.detail ?? detail;
      } catch {}
      throw new Error(detail);
    }

    const data = await resp.json();
    lastResult = data;
    renderResults(data);

  } catch (err) {
    clearInterval(msgTimer);
    resultsLoading.hidden = true;
    resultsSection.hidden = true;
    showToast(`Analysis failed: ${err.message}`);
  } finally {
    analyseBtn.disabled = false;
    clearBtn.disabled   = false;
  }
}

// ── Render results ────────────────────────────────────────────────────────────
function renderResults(data) {
  resultsLoading.hidden = true;
  resultsContent.hidden = false;

  const predictions = data.predictions ?? [];
  const primary     = predictions[0] ?? null;

  // ── Annotated image ───────────────────────────────────────────
  if (data.annotated_image) {
    annotatedImg.src = `data:image/jpeg;base64,${data.annotated_image}`;
  } else if (data.preview_image) {
    annotatedImg.src = `data:image/jpeg;base64,${data.preview_image}`;
  }

  // Badge on annotated image
  if (primary) {
    const sev = primary.info?.severity ?? "Unknown";
    if (sev === "None") {
      annotatedBadge.textContent = "Healthy";
      annotatedBadge.className = "annotated-badge healthy";
    } else if (sev === "Critical") {
      annotatedBadge.textContent = "Critical";
      annotatedBadge.className = "annotated-badge critical";
    } else {
      annotatedBadge.textContent = "Disease Detected";
      annotatedBadge.className = "annotated-badge diseased";
    }
  }

  // Processing meta
  const meta = data.image_metadata ?? {};
  const parts = [];
  if (meta.width && meta.height) parts.push(`${meta.width}×${meta.height}px`);
  if (meta.format) parts.push(meta.format);
  if (data.processing_time_s != null) parts.push(`${data.processing_time_s}s inference`);
  if (data.model_type) parts.push(`mode: ${data.model_type}`);
  processingMeta.textContent = parts.join("  ·  ");

  // ── Prediction cards ──────────────────────────────────────────
  predictionsList.innerHTML = "";

  const displayPreds = predictions.slice(0, 5);  // show top 5

  displayPreds.forEach((pred, idx) => {
    const card = buildPredictionCard(pred, idx);
    predictionsList.appendChild(card);

    // Trigger confidence bar animation after append
    requestAnimationFrame(() => {
      const bar = card.querySelector(".conf-bar");
      if (bar) bar.style.width = `${pred.confidence_pct}%`;
    });
  });

  // ── Treatment panel for top prediction ───────────────────────
  if (primary) {
    showTreatmentPanel(primary);
  }
}

function buildPredictionCard(pred, idx) {
  const info       = pred.info ?? {};
  const sev        = info.severity ?? "Unknown";
  const sevClass   = severityClass(sev);
  const cc         = confClass(pred.confidence);
  const isPrimary  = idx === 0;
  const isWarn     = sev === "High" || sev === "Moderate";
  const isDanger   = sev === "Critical";

  const card = document.createElement("div");
  card.className = [
    "prediction-card",
    isPrimary ? "primary" : "",
    isPrimary && isWarn   ? "warn"   : "",
    isPrimary && isDanger ? "danger" : "",
  ].filter(Boolean).join(" ");

  card.innerHTML = `
    <div class="pc-header">
      <div class="pc-title-wrap">
        <div class="pc-rank">${idx === 0 ? "Top Match" : `Match #${idx + 1}`}</div>
        <div class="pc-name">${escHtml(info.display_name ?? pred.class)}</div>
        <div class="pc-plant">${escHtml(info.plant ?? "")}</div>
      </div>
      <div class="pc-conf-badge ${cc}">${pred.confidence_pct}%</div>
    </div>
    <div class="conf-bar-wrap">
      <div class="conf-bar ${cc}" style="width:0"></div>
    </div>
    <div class="pc-footer">
      <span class="severity-chip ${sevClass}">
        ${severityIcon(sev)} ${sev === "None" ? "Healthy" : sev}
      </span>
      ${info.type ? `<span class="disease-type-chip">${escHtml(info.type)}</span>` : ""}
      ${idx > 0 ? `<button class="view-treatment-btn" data-idx="${idx}">View Details</button>` : ""}
    </div>
    ${idx === 0 && info.description
      ? `<p style="margin-top:14px;font-size:0.84rem;color:var(--text-dim);line-height:1.6">${escHtml(info.description)}</p>`
      : ""}
  `;

  // Alternate prediction "View Details" button
  const detailBtn = card.querySelector(".view-treatment-btn");
  if (detailBtn) {
    detailBtn.addEventListener("click", () => {
      const allPreds = lastResult?.predictions ?? [];
      showTreatmentPanel(allPreds[idx]);
      treatmentPanel.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  }

  return card;
}

function severityIcon(sev) {
  const icons = {
    None:     "●",
    Low:      "◆",
    Moderate: "▲",
    High:     "⬆",
    Critical: "⚠",
    Unknown:  "?",
  };
  return icons[sev] ?? "·";
}

// ── Treatment panel ───────────────────────────────────────────────────────────
function showTreatmentPanel(pred) {
  const info = pred.info ?? {};
  const sev  = info.severity ?? "Unknown";

  treatmentTitle.textContent = `${info.display_name ?? pred.class} — Treatment & Prevention`;

  // Type badge
  const tc = typeColor(info.type ?? "Unknown");
  treatmentTypeBadge.textContent = info.type ?? "Unknown";
  treatmentTypeBadge.style.background = tc.bg;
  treatmentTypeBadge.style.color      = tc.color;
  treatmentTypeBadge.style.borderColor = tc.color.replace(")", ",0.3)").replace("rgb(","rgba(");

  // Urgency banner
  let urgencyHtml = "";
  if (info.urgency && sev !== "None") {
    const cls = sev.toLowerCase() in { critical:"critical", high:"high", moderate:"moderate" }
      ? sev.toLowerCase() : "low";
    urgencyHtml = `
      <div class="urgency-banner ${cls}" role="alert">
        ⚠ <strong>Urgency:</strong> ${escHtml(info.urgency)}
      </div>`;
  }

  // Symptoms
  treatmentSymptomsCol.hidden = !info.symptoms?.length;
  symptomsList.innerHTML = (info.symptoms ?? [])
    .map(s => `<li>${escHtml(s)}</li>`).join("");

  // Treatment steps
  treatmentList.innerHTML = (info.treatment ?? []).length
    ? (info.treatment).map(t => `<li>${escHtml(t)}</li>`).join("")
    : "<li>No treatment steps available — plant appears healthy.</li>";

  // Prevention
  preventionList.innerHTML = (info.prevention ?? [])
    .map(p => `<li>${escHtml(p)}</li>`).join("");

  // Inject urgency banner before body
  const existing = treatmentPanel.querySelector(".urgency-banner");
  if (existing) existing.remove();
  if (urgencyHtml) {
    treatmentPanel.querySelector(".treatment-body")
      .insertAdjacentHTML("beforebegin", urgencyHtml);
  }

  treatmentPanel.hidden = false;
}

// ── Toast notification ────────────────────────────────────────────────────────
let toastTimer = null;
function showToast(message) {
  let toast = document.querySelector(".toast");
  if (!toast) {
    toast = document.createElement("div");
    toast.className = "toast";
    toast.setAttribute("role", "alert");
    toast.setAttribute("aria-live", "assertive");
    document.body.appendChild(toast);
  }

  toast.textContent = message;
  toast.classList.add("visible");

  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove("visible"), 5000);
}

// ── Helpers ───────────────────────────────────────────────────────────────────
function escHtml(str) {
  if (typeof str !== "string") return "";
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

// ── Event listeners ───────────────────────────────────────────────────────────

// Browse button
browseBtn.addEventListener("click", (e) => {
  e.stopPropagation();
  fileInput.click();
});
fileInput.addEventListener("change", () => {
  if (fileInput.files[0]) handleFile(fileInput.files[0]);
});

// Drop zone click
dropZone.addEventListener("click", () => fileInput.click());
dropZone.addEventListener("keydown", (e) => {
  if (e.key === "Enter" || e.key === " ") {
    e.preventDefault();
    fileInput.click();
  }
});

// Drag & drop
dropZone.addEventListener("dragenter", (e) => {
  e.preventDefault();
  dropZone.classList.add("drag-over");
});
dropZone.addEventListener("dragover", (e) => {
  e.preventDefault();
  dropZone.classList.add("drag-over");
});
dropZone.addEventListener("dragleave", (e) => {
  if (!dropZone.contains(e.relatedTarget)) {
    dropZone.classList.remove("drag-over");
  }
});
dropZone.addEventListener("drop", (e) => {
  e.preventDefault();
  dropZone.classList.remove("drag-over");
  const file = e.dataTransfer.files[0];
  if (file) handleFile(file);
});

// Global drag-over prevention (prevents browser navigation)
document.addEventListener("dragover", (e) => e.preventDefault());
document.addEventListener("drop",     (e) => e.preventDefault());

// Clear
clearBtn.addEventListener("click", clearSelection);

// Analyse
analyseBtn.addEventListener("click", runAnalysis);

// Analyse again
analyseAgainBtn.addEventListener("click", () => {
  clearSelection();
  document.getElementById("upload-section").scrollIntoView({ behavior: "smooth" });
});

// ── Init ──────────────────────────────────────────────────────────────────────
startHealthPolling();
