/**
 * script.js - Ruby
 * Generate, Explain, and Concept tabs each have their own output area.
 */

const API_BASE = "http://127.0.0.1:5000";

const EXTENSIONS = {
  html: "html", css: "css", javascript: "js",
  python: "py", java: "java", sql: "sql",
};

// Track language per tab independently
var generateLanguageCurrent = "python";
var explainLanguageCurrent  = "python";
var conceptLanguageCurrent  = "python";

// ---------------------------------------------------------------------------
// Rendering helpers
// ---------------------------------------------------------------------------

function renderCode(text, container) {
  renderMarkdown(text, container, generateLanguageCurrent);
}

function renderOutput(text, container) {
  var fenceMatch = text.trim().match(/^```[\w]*\n?([\s\S]*?)```$/);
  if (fenceMatch) {
    container.classList.remove("error");
    container.innerHTML = "";
    var pre = document.createElement("pre");
    var codeEl = document.createElement("code");
    codeEl.className = "language-" + generateLanguageCurrent;
    codeEl.textContent = fenceMatch[1];
    pre.appendChild(codeEl);
    container.appendChild(pre);
    if (window.hljs) window.hljs.highlightElement(codeEl);
    return;
  }

  renderMarkdown(text, container, generateLanguageCurrent);
}

function renderExplanation(text, container) {
  renderMarkdown(text, container, explainLanguageCurrent);
}

function renderMarkdown(text, container, fallbackLanguage) {
  container.classList.remove("error");
  container.innerHTML = "";

  var lines = String(text || "").replace(/\r\n/g, "\n").split("\n");
  var paragraph = [];
  var list = null;
  var inCode = false;
  var codeLang = "";
  var codeLines = [];

  function flushParagraph() {
    if (!paragraph.length) return;
    var p = document.createElement("p");
    p.innerHTML = inlineMarkdown(paragraph.join(" "));
    container.appendChild(p);
    paragraph = [];
  }

  function flushList() {
    if (list) {
      container.appendChild(list);
      list = null;
    }
  }

  function appendCodeBlock() {
    var pre = document.createElement("pre");
    var codeEl = document.createElement("code");
    codeEl.className = "language-" + (codeLang || fallbackLanguage || "");
    codeEl.textContent = codeLines.join("\n").replace(/\n$/, "");
    pre.appendChild(codeEl);
    container.appendChild(pre);
    if (window.hljs) window.hljs.highlightElement(codeEl);
  }

  lines.forEach(function (line) {
    var trimmed = line.trim();
    var fence = trimmed.match(/^```(\w+)?\s*$/);

    if (fence) {
      if (inCode) {
        appendCodeBlock();
        inCode = false;
        codeLang = "";
        codeLines = [];
      } else {
        flushParagraph();
        flushList();
        inCode = true;
        codeLang = fence[1] || fallbackLanguage || "";
        codeLines = [];
      }
      return;
    }

    if (inCode) {
      codeLines.push(line);
      return;
    }

    if (!trimmed) {
      flushParagraph();
      return;
    }

    var heading = trimmed.match(/^(#{1,3})\s+(.+)$/);
    var emojiHeading = trimmed.match(/^([📌📝⚙️✅💡📤🌍⚠️🔹]+)\s*(.+)$/u);
    var plainHeading = trimmed.match(/^([A-Z][A-Z\s-]{2,}):?$/);
    if (heading || emojiHeading || plainHeading) {
      flushParagraph();
      flushList();
      var h = document.createElement(heading && heading[1].length === 1 ? "h2" : "h3");
      h.innerHTML = inlineMarkdown(heading ? heading[2] : emojiHeading ? emojiHeading[2] : trimmed);
      container.appendChild(h);
      return;
    }

    var ordered = trimmed.match(/^(\d+)\.\s+(.+)$/);
    var unordered = trimmed.match(/^[-*]\s+(.+)$/);
    if (ordered || unordered) {
      flushParagraph();
      var tag = ordered ? "ol" : "ul";
      if (!list || list.tagName.toLowerCase() !== tag) {
        flushList();
        list = document.createElement(tag);
      }
      var li = document.createElement("li");
      li.innerHTML = inlineMarkdown(ordered ? ordered[2] : unordered[1]);
      list.appendChild(li);
      return;
    }

    flushList();
    paragraph.push(trimmed);
  });

  if (inCode) appendCodeBlock();
  flushParagraph();
  flushList();
}

function renderError(message, container) {
  container.classList.add("error");
  container.innerHTML = "<p>" + escapeHtml(message) + "</p>";
}

function renderConcept(text, container) {
  renderMarkdown(text, container, conceptLanguageCurrent || "python");
}

function inlineMarkdown(str) {
  return escapeHtml(str)
    .replace(/`([^`]+)`/g, "<code>$1</code>")
    .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
    .replace(/\*([^*]+)\*/g, "<em>$1</em>");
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

function setCurrentLanguage(language) {
  generateLanguageCurrent = language;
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
    btn.innerHTML = "Copied";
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

  if (!tabGenerate || !tabExplain || !tabConcept || !panelGenerate || !panelExplain || !panelConcept) {
    return;
  }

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
      generateProblemError.textContent = "Please enter a problem statement before generating.";
      generateProblem.focus();
      return;
    }
    if (problem.length < 5) {
      generateProblemError.textContent = "Problem statement is too short. Please describe what you need.";
      generateProblem.focus();
      return;
    }
    if (!language) {
      generateProblemError.textContent = "Please select a programming language.";
      return;
    }

    generateLanguageCurrent = language;
    setLoading(generateBtn, true);
    generateOutputBody.innerHTML = "<p class='output-placeholder'>Generating " + language + " code...</p>";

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
      explainCodeError.textContent = "Please paste your code before explaining.";
      explainCodeArea.focus();
      return;
    }
    if (code.length < 3) {
      explainCodeError.textContent = "Code is too short to explain. Please paste a valid snippet.";
      explainCodeArea.focus();
      return;
    }
    if (!language) {
      explainCodeError.textContent = "Please select the programming language.";
      return;
    }

    explainLanguageCurrent = language;
    setLoading(explainBtn, true);
    explainOutputBody.innerHTML = "<p class='output-placeholder'>Analysing and explaining your code...</p>";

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
      conceptTopicError.textContent = "Please enter a concept or topic.";
      conceptTopic.focus();
      return;
    }
    if (topic.length < 2) {
      conceptTopicError.textContent = "Topic is too short.";
      conceptTopic.focus();
      return;
    }

    conceptLanguageCurrent = language === "general" ? "python" : language;
    setLoading(conceptBtn, true);
    conceptOutputBody.innerHTML = "<p class='output-placeholder'>Explaining concept...</p>";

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
      else if (!panelExplain.classList.contains("hidden")) explainBtn.click();
      else conceptBtn.click();
    }
  });

  initTheme();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", initApp);
} else {
  initApp();
}

export {
  EXTENSIONS,
  applyTheme,
  escapeHtml,
  initTheme,
  renderError,
  renderOutput,
  setCurrentLanguage,
};
