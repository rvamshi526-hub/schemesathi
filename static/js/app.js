const selectedCategories = new Set();

document.querySelectorAll(".category-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    const cat = btn.dataset.category;
    const activeClasses = ["bg-teal-700", "text-white", "border-teal-700"];
    if (selectedCategories.has(cat)) {
      selectedCategories.delete(cat);
      btn.classList.remove(...activeClasses);
      btn.querySelectorAll("div").forEach((d) => d.classList.remove("text-teal-100", "text-white"));
    } else {
      selectedCategories.add(cat);
      btn.classList.add(...activeClasses);
      const divs = btn.querySelectorAll("div");
      if (divs[0]) divs[0].classList.add("text-white");
      if (divs[1]) divs[1].classList.add("text-teal-100");
    }
  });
});

function clearCategories() {
  selectedCategories.clear();
  document.querySelectorAll(".category-btn").forEach((btn) => {
    btn.classList.remove("bg-teal-700", "text-white", "border-teal-700");
    btn.querySelectorAll("div").forEach((d) => d.classList.remove("text-teal-100", "text-white"));
  });
}

function setStepBadge(stepNum, label) {
  const badge = document.getElementById("stepBadge");
  if (badge) badge.textContent = `Step ${stepNum} of 3 • ${label}`;
}

function showView(viewId) {
  ["step1View", "step2View", "step3View"].forEach((id) => {
    document.getElementById(id).classList.add("hidden");
  });
  document.getElementById(viewId).classList.remove("hidden");
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function goToStep1() {
  setStepBadge(1, "Domains");
  showView("step1View");
}

function goToStep2() {
  setStepBadge(2, "Eligibility");
  showView("step2View");
}

async function fetchMatches(payload) {
  const response = await fetch("/api/match-schemes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await response.json();
  renderResults(data.schemes || []);
  setStepBadge(3, "Results");
  showView("step3View");
}

async function browseAllInDomain() {
  const payload = {
    state: "Telangana",
    categories: Array.from(selectedCategories),
    query: document.getElementById("searchInput").value || "",
    strict_eligibility: false,
  };
  await fetchMatches(payload);
}

document.getElementById("eligibilityForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const payload = {
    state: "Telangana",
    categories: Array.from(selectedCategories),
    query: document.getElementById("searchInput").value || "",
    age: parseInt(document.getElementById("age").value, 10) || 0,
    income: parseInt(document.getElementById("income").value, 10) || 0,
    gender: document.getElementById("gender").value,
    caste: document.getElementById("caste").value,
    occupation: document.getElementById("occupation").value,
    area_type: document.getElementById("area_type").value,
    is_pwd: document.getElementById("is_pwd").checked,
    strict_eligibility: document.getElementById("strict_eligibility").checked,
  };

  try {
    await fetchMatches(payload);
  } catch (err) {
    console.error("Error fetching schemes:", err);
    alert("Could not connect to the backend. Verify Flask is running.");
  }
});

function renderResults(schemes) {
  document.getElementById("resultCount").textContent = schemes.length;
  const container = document.getElementById("resultsContainer");
  container.innerHTML = "";

  if (schemes.length === 0) {
    container.innerHTML = `
      <div class="md:col-span-2 bg-white border border-slate-200 rounded-2xl p-8 text-center text-slate-600">
        No matching Telangana schemes found for this combination. Try disabling strict eligibility or broadening domains.
      </div>`;
    return;
  }

  schemes.forEach((scheme) => {
    const card = document.createElement("article");
    card.className = "bg-white border border-slate-200 rounded-2xl p-5 shadow-sm flex flex-col justify-between";
    card.innerHTML = `
      <div>
        <div class="flex items-center justify-between gap-2 mb-2">
          <span class="text-xs font-semibold px-2.5 py-1 rounded-full bg-teal-50 text-teal-800 border border-teal-200">
            ${scheme.category}
          </span>
          <span class="text-xs text-slate-500">Verified ${scheme.last_verified || "2026"}</span>
        </div>
        <h3 class="text-lg font-bold text-slate-900">${scheme.name}</h3>
        <p class="text-xs text-slate-500 mt-0.5">${scheme.department || "Government of Telangana"}</p>
        <p class="text-sm text-slate-700 mt-3">${scheme.description}</p>
        <div class="mt-3 text-sm bg-slate-50 rounded-lg p-3 border border-slate-100">
          <span class="font-semibold text-slate-900">Key Benefit:</span> ${scheme.benefits || "Check official portal"}
        </div>
        <p class="text-xs text-slate-600 mt-2.5">
          <span class="font-semibold text-slate-800">Documents:</span> ${scheme.documents_required || "Aadhaar, residence proof"}
        </p>
      </div>
      <div class="mt-4 pt-3 border-t border-slate-100 flex items-center justify-between">
        <span class="text-xs text-slate-500">${scheme.state}</span>
        <a href="${scheme.official_url}" target="_blank" rel="noopener noreferrer"
           class="text-sm font-semibold text-teal-700 hover:underline">
          Official Portal →
        </a>
      </div>
    `;
    container.appendChild(card);
  });
}