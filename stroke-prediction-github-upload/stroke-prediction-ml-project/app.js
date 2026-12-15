/* =========================================================
   CardioGuard frontend
   Replace API_BASE with your backend URL.
   The frontend expects POST /api/predict to return:
   {
     "risk_pct": 42.7,
     "band": "Moderate",
     "derived": {...},
     "risk_factors": [
       {"name":"Systolic Blood Pressure","value":120,"shap":0.21,"note":"..."}
     ],
     "protective_factors": [...],
     "summary":"..."
   }
   ========================================================= */

const API_BASE = "http://127.0.0.1:8000";

const $ = (s) => document.querySelector(s);
const $$ = (s) => [...document.querySelectorAll(s)];

let currentUser = JSON.parse(localStorage.getItem("cg_current_user") || "null");

const defaultProfile = {
  doctorName: "Dr. Sarah Fernando",
  doctorSpeciality: "Cardiology",
  doctorDetails: "Cardiology • CardioGuard Clinical Support"
};

function toast(message) {
  const el = $("#toast");
  el.textContent = message;
  el.classList.add("show");
  setTimeout(() => el.classList.remove("show"), 2600);
}

function initials(name = "Patient") {
  return name.split(" ").filter(Boolean).slice(0,2).map(x => x[0]).join("").toUpperCase();
}

function getUsers() {
  return JSON.parse(localStorage.getItem("cg_users") || "[]");
}
function saveUsers(users) {
  localStorage.setItem("cg_users", JSON.stringify(users));
}
function getHistory() {
  if (!currentUser) return [];
  return JSON.parse(localStorage.getItem(`cg_history_${currentUser.email}`) || "[]");
}
function saveHistory(items) {
  if (!currentUser) return;
  localStorage.setItem(`cg_history_${currentUser.email}`, JSON.stringify(items));
}
function getProfile() {
  if (!currentUser) return defaultProfile;
  return JSON.parse(localStorage.getItem(`cg_profile_${currentUser.email}`) || JSON.stringify(defaultProfile));
}
function saveProfile(profile) {
  if (!currentUser) return;
  localStorage.setItem(`cg_profile_${currentUser.email}`, JSON.stringify(profile));
}

function openAuth(mode = "login") {
  $("#authModal").classList.remove("hidden");
  showAuthPanel(mode);
}
function closeAuth() { $("#authModal").classList.add("hidden"); }
function showAuthPanel(mode) {
  $("#loginPanel").classList.toggle("hidden", mode !== "login");
  $("#signupPanel").classList.toggle("hidden", mode !== "signup");
}

$$("[data-open-auth]").forEach(btn => btn.addEventListener("click", () => openAuth(btn.dataset.openAuth)));
$$("[data-close-modal]").forEach(btn => btn.addEventListener("click", closeAuth));
$$("[data-switch-auth]").forEach(btn => btn.addEventListener("click", () => showAuthPanel(btn.dataset.switchAuth)));
$$("[data-scroll]").forEach(btn => btn.addEventListener("click", () => document.getElementById(btn.dataset.scroll).scrollIntoView()));

$("#signupForm").addEventListener("submit", e => {
  e.preventDefault();
  const firstName = $("#signupFirstName").value.trim();
  const lastName = $("#signupLastName").value.trim();
  const email = $("#signupEmail").value.trim().toLowerCase();
  const password = $("#signupPassword").value;

  const users = getUsers();
  if (users.some(u => u.email === email)) {
    toast("An account with that email already exists.");
    return;
  }

  const user = { firstName, lastName, email, password };
  users.push(user);
  saveUsers(users);
  currentUser = { firstName, lastName, email };
  localStorage.setItem("cg_current_user", JSON.stringify(currentUser));
  saveProfile(defaultProfile);
  closeAuth();
  showApp();
  toast("Account created.");
});

$("#loginForm").addEventListener("submit", e => {
  e.preventDefault();
  const email = $("#loginEmail").value.trim().toLowerCase();
  const password = $("#loginPassword").value;
  const user = getUsers().find(u => u.email === email && u.password === password);

  if (!user) {
    toast("Invalid email or password.");
    return;
  }

  currentUser = { firstName:user.firstName, lastName:user.lastName, email:user.email };
  localStorage.setItem("cg_current_user", JSON.stringify(currentUser));
  closeAuth();
  showApp();
  toast("Welcome back.");
});

$("#logoutBtn").addEventListener("click", () => {
  currentUser = null;
  localStorage.removeItem("cg_current_user");
  $("#appView").classList.add("hidden");
  $("#guestView").classList.remove("hidden");
  toast("Logged out.");
});

function showApp() {
  $("#guestView").classList.add("hidden");
  $("#appView").classList.remove("hidden");
  hydrateUser();
  renderHistory();
  loadSettings();
}

function hydrateUser() {
  if (!currentUser) return;
  const full = `${currentUser.firstName} ${currentUser.lastName}`.trim();
  $("#welcomeName").textContent = currentUser.firstName || "Patient";
  $("#sidebarName").textContent = full;
  $("#sidebarEmail").textContent = currentUser.email;
  $("#topUserName").textContent = currentUser.firstName || "Patient";
  $("#sidebarAvatar").textContent = initials(full);
  $("#topAvatar").textContent = initials(full);
  $("#profileAvatar").textContent = initials(full);
  $("#profileFullName").textContent = full;
  $("#profileEmail").textContent = currentUser.email;

  const profile = getProfile();
  $("#doctorName").textContent = profile.doctorName;
  $("#doctorDetails").textContent = `${profile.doctorSpeciality} • ${profile.doctorDetails}`;
  $("#profileFirstName").value = currentUser.firstName || "";
  $("#profileLastName").value = currentUser.lastName || "";
  $("#profileEmailInput").value = currentUser.email;
  $("#doctorNameInput").value = profile.doctorName;
  $("#doctorSpecialityInput").value = profile.doctorSpeciality;
  $("#doctorDetailsInput").value = profile.doctorDetails;

  const history = getHistory();
  if (history.length) {
    const latest = history[0];
    $("#lastResultBadge").textContent = `${latest.band} • ${Number(latest.risk_pct).toFixed(1)}%`;
  }
}

$$(".nav-item").forEach(btn => btn.addEventListener("click", () => navigate(btn.dataset.page)));
$$(".profile-chip").forEach(btn => btn.addEventListener("click", () => navigate("profile")));

function navigate(page) {
  $$(".nav-item").forEach(b => b.classList.toggle("active", b.dataset.page === page));
  $$(".page").forEach(p => p.classList.toggle("active", p.id === `page-${page}`));
  if (page === "history") renderHistory();
  if (page === "profile") hydrateUser();
  window.scrollTo({top:0, behavior:"smooth"});
}

$("#stress").addEventListener("input", e => $("#stressValue").textContent = e.target.value);

function collectFormData() {
  const symptoms = {};
  $$('input[name="symptom"]').forEach(cb => symptoms[cb.value] = cb.checked);

  return {
    age: Number($("#age").value),
    gender: $("#gender").value,
    stress: Number($("#stress").value),
    height: Number($("#height").value),
    weight: Number($("#weight").value),
    glucose: Number($("#glucose").value),
    sbp: Number($("#sbp").value),
    dbp: Number($("#dbp").value),
    total_chol: Number($("#totalChol").value),
    hdl: Number($("#hdl").value),
    ldl: Number($("#ldl").value),
    alcohol: $("#alcohol").value,
    smoking: $("#smoking").value,
    activity: $("#activity").value,
    symptoms
  };
}

$("#predictionForm").addEventListener("submit", async e => {
  e.preventDefault();

  const btn = $("#predictBtn");
  btn.disabled = true;
  btn.textContent = "Calculating…";

  const raw = collectFormData();

  try {
    const response = await fetch(`${API_BASE}/api/predict`, {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify(raw)
    });

    if (!response.ok) throw new Error(`Prediction API returned ${response.status}`);
    const result = await response.json();

    renderResult(result);
    saveAssessment(raw, result);
    $("#resultSection").classList.remove("hidden");
    $("#resultSection").scrollIntoView({behavior:"smooth", block:"start"});
  } catch (err) {
    console.error(err);
    toast("Prediction server is not connected. Start the Python API first.");
  } finally {
    btn.disabled = false;
    btn.textContent = "Generate prediction →";
  }
});

function bandColor(band) {
  if (band === "Low") return "#2e7d32";
  if (band === "Moderate") return "#f9a825";
  if (band === "High") return "#ef6c00";
  return "#c62828";
}

function renderResult(r) {
  const pct = Math.max(0, Math.min(100, Number(r.risk_pct)));
  const color = bandColor(r.band);

  $("#riskRing").style.setProperty("--pct", `${pct}%`);
  $("#riskRing").style.setProperty("--risk-color", color);
  $("#riskScore").textContent = `${pct.toFixed(1)}%`;
  $("#riskBand").textContent = `${r.band} risk`;
  $("#riskBand").style.color = color;
  $("#riskBand").style.background = `${color}18`;
  $("#riskSummary").textContent = r.summary || "Review the contributing factors below.";

  const derived = r.derived || {};
  const labels = {
    "Average Glucose Level":"Glucose",
    "Stress Levels":"Stress",
    "Body Mass Index (BMI)":"BMI",
    "Cholesterol_Ratio":"Chol/HDL ratio",
    "LDL":"LDL",
    "Age":"Age",
    "MAP":"MAP",
    "Pulse_Pressure":"Pulse pressure",
    "Systolic_BP":"Systolic BP",
    "HDL":"HDL",
    "Diastolic_BP":"Diastolic BP",
    "Symptom_Count":"Symptoms",
    "Alcohol Intake":"Alcohol code",
    "Smoking Status":"Smoking code",
    "Physical Activity":"Activity code"
  };

  $("#derivedMetrics").innerHTML = Object.entries(derived).map(([key,value]) =>
    `<div class="metric"><small>${labels[key] || key}</small><strong>${Number(value).toFixed(1)}</strong></div>`
  ).join("");

  renderFactors("#riskFactors", r.risk_factors || [], "up");
  renderFactors("#protectiveFactors", r.protective_factors || [], "down");
  $("#meaningText").textContent = r.summary || "";
}

function renderFactors(selector, factors, type) {
  const el = $(selector);
  if (!factors.length) {
    el.innerHTML = `<p class="muted">No dominant factors were identified in this direction.</p>`;
    return;
  }
  el.innerHTML = factors.map(f => `
    <div class="factor ${type}">
      <div>
        <span class="factor-name">${escapeHtml(f.name)}</span>
        <span class="factor-note">${escapeHtml(f.note || "")}</span>
      </div>
      <span class="factor-value">${type === "up" ? "+" : ""}${Number(f.shap).toFixed(3)}</span>
    </div>
  `).join("");
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, m => ({
    "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#039;"
  }[m]));
}

function saveAssessment(raw, result) {
  const history = getHistory();
  history.unshift({
    id: Date.now(),
    date: new Date().toLocaleString(),
    risk_pct: result.risk_pct,
    band: result.band,
    raw
  });
  saveHistory(history.slice(0, 50));
  renderHistory();
  $("#lastResultBadge").textContent = `${result.band} • ${Number(result.risk_pct).toFixed(1)}%`;
}

function renderHistory() {
  const history = getHistory();
  const el = $("#historyList");
  if (!history.length) {
    el.innerHTML = `<div class="history-empty">No assessments yet. Generate your first prediction from the Dashboard.</div>`;
    return;
  }
  el.innerHTML = `
    <div class="history-row" style="font-weight:800;color:var(--muted)">
      <span>Date</span><span>Risk</span><span>Band</span><span>Action</span>
    </div>
    ${history.map(h => `
      <div class="history-row">
        <span>${escapeHtml(h.date)}</span>
        <span>${Number(h.risk_pct).toFixed(1)}%</span>
        <span style="color:${bandColor(h.band)};font-weight:800">${escapeHtml(h.band)}</span>
        <button class="btn btn-soft" onclick="restoreAssessment(${h.id})">View</button>
      </div>
    `).join("")}
  `;
}

window.restoreAssessment = function(id) {
  const item = getHistory().find(h => h.id === id);
  if (!item) return;
  navigate("dashboard");
  renderFormFromRaw(item.raw);
  toast("Assessment loaded into the form.");
};

function renderFormFromRaw(r) {
  $("#age").value = r.age;
  $("#gender").value = r.gender;
  $("#stress").value = r.stress;
  $("#stressValue").textContent = r.stress;
  $("#height").value = r.height;
  $("#weight").value = r.weight;
  $("#glucose").value = r.glucose;
  $("#sbp").value = r.sbp;
  $("#dbp").value = r.dbp;
  $("#totalChol").value = r.total_chol;
  $("#hdl").value = r.hdl;
  $("#ldl").value = r.ldl;
  $("#alcohol").value = r.alcohol;
  $("#smoking").value = r.smoking;
  $("#activity").value = r.activity;
  $$('input[name="symptom"]').forEach(cb => cb.checked = !!r.symptoms?.[cb.value]);
}

$("#newAssessmentBtn").addEventListener("click", () => {
  $("#resultSection").classList.add("hidden");
  $("#predictionForm").scrollIntoView({behavior:"smooth"});
});

$("#clearHistoryBtn").addEventListener("click", () => {
  if (!currentUser) return;
  if (confirm("Clear all locally stored assessment history?")) {
    saveHistory([]);
    renderHistory();
    $("#lastResultBadge").textContent = "No assessment yet";
  }
});

$("#profileForm").addEventListener("submit", e => {
  e.preventDefault();
  currentUser.firstName = $("#profileFirstName").value.trim();
  currentUser.lastName = $("#profileLastName").value.trim();
  currentUser.email = $("#profileEmailInput").value.trim().toLowerCase();
  localStorage.setItem("cg_current_user", JSON.stringify(currentUser));

  const profile = {
    doctorName: $("#doctorNameInput").value.trim() || defaultProfile.doctorName,
    doctorSpeciality: $("#doctorSpecialityInput").value.trim() || defaultProfile.doctorSpeciality,
    doctorDetails: $("#doctorDetailsInput").value.trim() || defaultProfile.doctorDetails
  };
  saveProfile(profile);
  hydrateUser();
  toast("Profile updated.");
});

function loadSettings() {
  const theme = localStorage.getItem("cg_theme") || "light";
  const font = localStorage.getItem("cg_font") || "normal";
  const motion = localStorage.getItem("cg_motion") === "true";

  document.body.classList.toggle("dark", theme === "dark");
  document.body.classList.toggle("large", font === "large");
  document.body.classList.toggle("xl", font === "xl");
  document.body.classList.toggle("reduce-motion", motion);

  $("#themeSelect").value = theme;
  $("#fontSelect").value = font;
  $("#motionToggle").checked = motion;
}

$("#themeSelect").addEventListener("change", e => {
  localStorage.setItem("cg_theme", e.target.value);
  loadSettings();
});
$("#fontSelect").addEventListener("change", e => {
  localStorage.setItem("cg_font", e.target.value);
  loadSettings();
});
$("#motionToggle").addEventListener("change", e => {
  localStorage.setItem("cg_motion", e.target.checked);
  loadSettings();
});

if (currentUser) showApp();
