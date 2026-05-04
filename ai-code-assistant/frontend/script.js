/**
 * script.js — AI Code Assistant
 * Generate and Explain tabs each have their own independent output area.
 */

const API_BASE = "http://127.0.0.1:5000";

const EXTENSIONS = {
  html: "html", css: "css", javascript: "js",
  python: "py", java: "java", sql: "sql",
};

// Track language per tab independently
var generateLanguageCurrent = "python";
var explainLanguageCurrent  = "python";

// ---------------------------------------------------------------------------
// Rendering helpers
// ---------------------------------------------------------------------------

function renderCode(text, container) {
  container.classList.remove("error");
  container.innerHTML = "";

  // Try to extract a fenced code block first
  var fenceMatch = text.match(/```[\w]*\n?([\s\S]*?)```/);
  var codeText   = fenceMatch ? fenceMatch[1].trim() : text.trim();

  var pre    = document.createElement("pre");
  var codeEl = document.createElement("code");
  codeEl.className   = "language-" + generateLanguageCurrent;
  codeEl.textContent = codeText;
  pre.appendChild(codeEl);
  container.appendChild(pre);

  if (window.hljs) {
    window.hljs.highlightElement(codeEl);
  }
}

function renderExplanation(text, container) {
  container.classList.remove("error");
  container.innerHTML = "";

  var lines = text.split("\n");
  lines.forEach(function (line) {
    var trimmed = line.trim();
    if (!trimmed) return;

    var row = document.createElement("div");
    row.style.cssText = "display:flex; gap:0.6rem; padding:0.35rem 0; border-bottom:1px solid var(--output-border); font-size:0.9rem;";

    // Check if it matches "Line N → explanation"
    var match = trimmed.match(/^Line\s+(\d+)\s*[→\-:]\s*(.+)$/i);
    if (match) {
      var badge = document.createElement("span");
      badge.textContent = "Line " + match[1];
      badge.style.cssText = "flex-shrink:0; font-weight:700; color:var(--color-border-focus); min-width:52px;";

      var arrow = document.createElement("span");
      arrow.textContent = "→";
      arrow.style.cssText = "flex-shrink:0; color:var(--color-text-muted);";

      var desc = document.createElement("span");
      desc.textContent = match[2];

      row.appendChild(badge);
      row.appendChild(arrow);
      row.appendChild(desc);
    } else {
      row.textContent = trimmed;
    }

    container.appendChild(row);
  });
}

function renderError(message, container) {
  container.classList.add("error");
  container.innerHTML = "<p>⚠️ " + escapeHtml(message) + "</p>";
}

function renderConcept(text, container) {
  container.classList.remove("error");
  container.innerHTML = "";

  var lines = text.split("\n");
  lines.forEach(function (line) {
    var trimmed = line.trim();
    if (!trimmed) {
      // blank line = small spacer
      var spacer = document.createElement("div");
      spacer.style.height = "0.4rem";
      container.appendChild(spacer);
      return;
    }

    // Section headers: lines starting with 📌 📝 ⚙️ ✅ 💡
    if (/^[📌📝⚙✅💡]/.test(trimmed)) {
      var h = document.createElement("h3");
      h.textContent = trimmed;
      h.style.cssText = "margin:1rem 0 0.3rem; font-size:0.95rem; font-weight:700; color:var(--color-border-focus);";
      container.appendChild(h);
    }
    // Code lines (indented or look like code)
    else if (/^(for |while |if |def |class |SELECT |INSERT |UPDATE |DELETE |CREATE |<|\.|\{)/.test(trimmed) || line.startsWith("    ") || line.startsWith("\t")) {
      var pre = document.createElement("pre");
      var code = document.createElement("code");
      code.textContent = trimmed;
      code.style.cssText = "font-family:var(--font-mono); font-size:0.85rem;";
      pre.appendChild(code);
      pre.style.cssText = "background:var(--bg-output); padding:0.5rem 0.75rem; border-radius:6px; margin:0.2rem 0; overflow-x:auto;";
      container.appendChild(pre);
      if (window.hljs) window.hljs.highlightElement(code);
    }
    // Normal text
    else {
      var p = document.createElement("p");
      p.textContent = trimmed;
      p.style.marginBottom = "0.2rem";
      container.appendChild(p);
    }
  });
}

function escapeHtml(str) {
  return str
    .replace(/&/g, "&amp;").replace(/</g, "&lt;")
    .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

// ---------------------------------------------------------------------------
// Dark Mode
// ---------------------------------------------------------------------------

function applyTheme(dark) {
  document.body.classList.toggle("dark", dark);
  var toggle = document.getElementById("darkModeToggle");
  if (toggle) toggle.checked = dark;
  var hljsTheme = document.getElementById("hljs-theme");
  if (hljsTheme) {
    hljsTheme.href = dark
      ? "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github-dark.min.css"
      : "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github.min.css";
  }
}

function initTheme() {
  try {
    var saved = localStorage.getItem("ai-code-assistant-theme");
    if (saved === "dark")       applyTheme(true);
    else if (saved === "light") applyTheme(false);
    else applyTheme(window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches);
  } catch (e) {}
}

// ---------------------------------------------------------------------------
// API
// ---------------------------------------------------------------------------

function callApi(endpoint, body) {
  return fetch(API_BASE + endpoint, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  }).then(function (res) {
    return res.json().then(function (data) {
      if (!res.ok) throw new Error(data.error || ("Server error HTTP " + res.status));
      return data.output;
    });
  });
}

// ---------------------------------------------------------------------------
// Copy helper
// ---------------------------------------------------------------------------

function copyText(text, btn) {
  var orig = btn.innerHTML;
  function done() {
    btn.innerHTML = "✅ Copied!";
    setTimeout(function () { btn.innerHTML = orig; }, 2000);
  }
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(done).catch(function () {
      fallbackCopy(text); done();
    });
  } else {
    fallbackCopy(text); done();
  }
}

function fallbackCopy(text) {
  var ta = document.createElement("textarea");
  ta.value = text;
  ta.style.cssText = "position:fixed;opacity:0";
  document.body.appendChild(ta);
  ta.select();
  document.execCommand("copy");
  document.body.removeChild(ta);
}

// ---------------------------------------------------------------------------
// App init
// ---------------------------------------------------------------------------

function initApp() {
  var tabGenerate   = document.getElementById("tab-generate");
  var tabExplain    = document.getElementById("tab-explain");
  var tabConcept    = document.getElementById("tab-concept");
  var panelGenerate = document.getElementById("panel-generate");
  var panelExplain  = document.getElementById("panel-explain");
  var panelConcept  = document.getElementById("panel-concept");

  // Generate tab elements
  var generateProblem      = document.getElementById("generateProblem");
  var generateLanguage     = document.getElementById("generateLanguage");
  var generateBtn          = document.getElementById("generateBtn");
  var generateProblemError = document.getElementById("generateProblemError");
  var generateOutputBody   = document.getElementById("generateOutputBody");
  var generateCopyBtn      = document.getElementById("generateCopyBtn");
  var generateDownloadBtn  = document.getElementById("generateDownloadBtn");

  // Explain tab elements
  var explainCodeArea  = document.getElementById("explainCode");
  var explainLanguage  = document.getElementById("explainLanguage");
  var explainBtn       = document.getElementById("explainBtn");
  var explainCodeError = document.getElementById("explainCodeError");
  var explainOutputBody = document.getElementById("explainOutputBody");
  var explainCopyBtn   = document.getElementById("explainCopyBtn");

  // Concept tab elements
  var conceptTopic      = document.getElementById("conceptTopic");
  var conceptLanguage   = document.getElementById("conceptLanguage");
  var conceptBtn        = document.getElementById("conceptBtn");
  var conceptTopicError = document.getElementById("conceptTopicError");
  var conceptOutputBody = document.getElementById("conceptOutputBody");
  var conceptCopyBtn    = document.getElementById("conceptCopyBtn");

  var darkToggle = document.getElementById("darkModeToggle");

  // ---- Tabs ----
  function activateTab(tab) {
    var isGen     = tab === "generate";
    var isExp     = tab === "explain";
    var isCon     = tab === "concept";
    tabGenerate.classList.toggle("active", isGen);
    tabExplain.classList.toggle("active",  isExp);
    tabConcept.classList.toggle("active",  isCon);
    tabGenerate.setAttribute("aria-selected", String(isGen));
    tabExplain.setAttribute("aria-selected",  String(isExp));
    tabConcept.setAttribute("aria-selected",  String(isCon));
    panelGenerate.classList.toggle("hidden", !isGen);
    panelExplain.classList.toggle("hidden",  !isExp);
    panelConcept.classList.toggle("hidden",  !isCon);
    generateProblemError.textContent = "";
    explainCodeError.textContent = "";
    if (conceptTopicError) conceptTopicError.textContent = "";
  }
  tabGenerate.addEventListener("click", function () { activateTab("generate"); });
  tabExplain.addEventListener("click",  function () { activateTab("explain"); });
  tabConcept.addEventListener("click",  function () { activateTab("concept"); });

  // ---- Loading ----
  function setLoading(btn, on) {
    btn.classList.toggle("loading", on);
    btn.disabled = on;
  }

  // ---- Generate ----
  generateBtn.addEventListener("click", function () {
    generateProblemError.textContent = "";
    var problem  = generateProblem.value.trim();
    var language = generateLanguage.value;

    // Rule 1: Input validation
    if (!problem) {
      generateProblemError.textContent = "⚠️ Please enter a problem statement before generating.";
      generateProblem.focus();
      return;
    }
    if (problem.length < 5) {
      generateProblemError.textContent = "⚠️ Problem statement is too short. Please describe what you need.";
      generateProblem.focus();
      return;
    }
    if (!language) {
      generateProblemError.textContent = "⚠️ Please select a programming language.";
      return;
    }

    generateLanguageCurrent = language;
    setLoading(generateBtn, true);
    generateOutputBody.innerHTML = "<p class='output-placeholder'>⏳ Generating " + language + " code…</p>";

    callApi("/generate", { problem: problem, language: language })
      .then(function (output) {
        renderCode(output, generateOutputBody);
      })
      .catch(function (err) {
        renderError(err.message, generateOutputBody);
      })
      .finally(function () {
        setLoading(generateBtn, false);
      });
  });

  // ---- Explain ----
  explainBtn.addEventListener("click", function () {
    explainCodeError.textContent = "";
    var code     = explainCodeArea.value.trim();
    var language = explainLanguage.value;

    // Rule 1: Input validation
    if (!code) {
      explainCodeError.textContent = "⚠️ Please paste your code before explaining.";
      explainCodeArea.focus();
      return;
    }
    if (code.length < 3) {
      explainCodeError.textContent = "⚠️ Code is too short to explain. Please paste a valid snippet.";
      explainCodeArea.focus();
      return;
    }
    if (!language) {
      explainCodeError.textContent = "⚠️ Please select the programming language.";
      return;
    }

    explainLanguageCurrent = language;
    setLoading(explainBtn, true);
    explainOutputBody.innerHTML = "<p class='output-placeholder'>⏳ Analysing and explaining your code…</p>";

    callApi("/explain", { code: code, language: language })
      .then(function (output) {
        renderExplanation(output, explainOutputBody);
      })
      .catch(function (err) {
        renderError(err.message, explainOutputBody);
      })
      .finally(function () {
        setLoading(explainBtn, false);
      });
  });

  // ---- Copy (Generate) ----
  generateCopyBtn.addEventListener("click", function () {
    var text = generateOutputBody.innerText.trim();
    if (text && !generateOutputBody.querySelector(".output-placeholder")) {
      copyText(text, generateCopyBtn);
    }
  });

  // ---- Download (Generate) ----
  generateDownloadBtn.addEventListener("click", function () {
    var text = generateOutputBody.innerText.trim();
    if (!text || generateOutputBody.querySelector(".output-placeholder")) return;
    var ext  = EXTENSIONS[generateLanguageCurrent] || "txt";
    var blob = new Blob([text], { type: "text/plain;charset=utf-8" });
    var url  = URL.createObjectURL(blob);
    var a    = document.createElement("a");
    a.href = url; a.download = "output." + ext;
    document.body.appendChild(a); a.click();
    document.body.removeChild(a); URL.revokeObjectURL(url);
  });

  // ---- Copy (Explain) ----
  explainCopyBtn.addEventListener("click", function () {
    var text = explainOutputBody.innerText.trim();
    if (text && !explainOutputBody.querySelector(".output-placeholder")) {
      copyText(text, explainCopyBtn);
    }
  });

  // ---- Concept ----
  conceptBtn.addEventListener("click", function () {
    conceptTopicError.textContent = "";
    var topic    = conceptTopic.value.trim();
    var language = conceptLanguage.value;

    if (!topic) {
      conceptTopicError.textContent = "⚠️ Please enter a concept or topic.";
      conceptTopic.focus();
      return;
    }
    if (topic.length < 2) {
      conceptTopicError.textContent = "⚠️ Topic is too short.";
      conceptTopic.focus();
      return;
    }

    setLoading(conceptBtn, true);
    conceptOutputBody.innerHTML = "<p class='output-placeholder'>⏳ Explaining concept…</p>";

    callApi("/concept", { topic: topic, language: language })
      .then(function (output) {
        renderConcept(output, conceptOutputBody);
      })
      .catch(function (err) {
        renderError(err.message, conceptOutputBody);
      })
      .finally(function () {
        setLoading(conceptBtn, false);
      });
  });

  // ---- Copy (Concept) ----
  conceptCopyBtn.addEventListener("click", function () {
    var text = conceptOutputBody.innerText.trim();
    if (text && !conceptOutputBody.querySelector(".output-placeholder")) {
      copyText(text, conceptCopyBtn);
    }
  });

  // ---- Dark Mode ----
  darkToggle.addEventListener("change", function () {
    var isDark = darkToggle.checked;
    applyTheme(isDark);
    try { localStorage.setItem("ai-code-assistant-theme", isDark ? "dark" : "light"); } catch (e) {}
  });

  // ---- Ctrl+Enter shortcut ----
  document.addEventListener("keydown", function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      if (!panelGenerate.classList.contains("hidden")) generateBtn.click();
      else explainBtn.click();
    }
  });

  initTheme();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", initApp);
} else {
  initApp();
}
