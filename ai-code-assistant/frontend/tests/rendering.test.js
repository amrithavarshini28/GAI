/**
 * rendering.test.js
 * -----------------
 * Unit tests for frontend rendering functions in script.js.
 *
 * Tests cover:
 *   - renderOutput: fenced code blocks and plain text
 *   - renderError: .error class and message output
 *   - escapeHtml: HTML special character escaping
 *   - applyTheme: dark class toggling on document.body
 *   - initTheme: reading localStorage and applying the correct theme
 *
 * Requirements: 6.1, 6.2, 6.6, 9.2, 9.3, 9.4
 */

import { describe, it, expect, beforeEach, afterEach } from "vitest";
import {
  renderOutput,
  renderError,
  escapeHtml,
  applyTheme,
  initTheme,
} from "../script.js";

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

/** Create a fresh <div id="outputBody"> and attach it to document.body. */
function createOutputBody() {
  const div = document.createElement("div");
  div.id = "outputBody";
  document.body.appendChild(div);
  return div;
}

// ---------------------------------------------------------------------------
// renderOutput
// ---------------------------------------------------------------------------

describe("renderOutput", () => {
  let container;

  beforeEach(() => {
    container = createOutputBody();
  });

  afterEach(() => {
    container.remove();
    // Remove dark class left over from any theme tests
    document.body.classList.remove("dark");
  });

  // 8.1 — fenced code block produces <pre><code> element
  it("fenced code block produces a <pre><code> element with matching textContent", () => {
    // Requirements: 6.1, 6.2
    const code = 'print("hello world")';
    const input = `\`\`\`python\n${code}\n\`\`\``;

    renderOutput(input, container);

    const pre = container.querySelector("pre");
    expect(pre).not.toBeNull();

    const codeEl = pre.querySelector("code");
    expect(codeEl).not.toBeNull();
    expect(codeEl.textContent).toBe(code + "\n");
  });

  // 8.2 — plain text produces <p> elements
  it("plain text produces <p> elements", () => {
    // Requirements: 6.1
    const input = "This is a plain text response from the AI.";

    renderOutput(input, container);

    const paragraphs = container.querySelectorAll("p");
    expect(paragraphs.length).toBeGreaterThan(0);
    expect(paragraphs[0].textContent).toBe(input);
  });

  it("multiple plain-text paragraphs separated by blank lines each become a <p>", () => {
    // Requirements: 6.1
    const input = "First paragraph.\n\nSecond paragraph.";

    renderOutput(input, container);

    const paragraphs = container.querySelectorAll("p");
    expect(paragraphs.length).toBe(2);
    expect(paragraphs[0].textContent).toBe("First paragraph.");
    expect(paragraphs[1].textContent).toBe("Second paragraph.");
  });

  it("renders markdown headings, ordered lists, bold text, and fenced code", () => {
    const input = [
      "📌 DEFINITION",
      "TCP keeps data in **order**.",
      "",
      "1. **Handshake:** Connect.",
      "",
      "2. **Chunking:** Split data.",
      "",
      "```python",
      "import socket",
      "```",
    ].join("\n");

    renderOutput(input, container);

    expect(container.querySelector("h3").textContent).toContain("DEFINITION");
    expect(container.querySelectorAll("ol li")).toHaveLength(2);
    expect(container.querySelector("strong").textContent).toBe("order");
    expect(container.querySelector("pre code").textContent).toBe("import socket");
  });

  it("strips decorative model heading markers from rendered headings", () => {
    renderOutput("🔹 PROBLEM UNDERSTANDING\nDetails here.", container);

    expect(container.querySelector("h3").textContent).toBe("PROBLEM UNDERSTANDING");
    expect(container.textContent).not.toContain("🔹");
  });
});

// ---------------------------------------------------------------------------
// renderError
// ---------------------------------------------------------------------------

describe("renderError", () => {
  let container;

  beforeEach(() => {
    container = createOutputBody();
  });

  afterEach(() => {
    container.remove();
    document.body.classList.remove("dark");
  });

  // 8.3 - adds .error class and renders the message
  it("adds the .error class to the container", () => {
    // Requirements: 6.6
    renderError("some error", container);
    expect(container.classList.contains("error")).toBe(true);
  });

  it("does not add decorative warning icons to the rendered output", () => {
    // Requirements: 6.6
    renderError("some error", container);
    expect(container.textContent).not.toContain("⚠️");
  });

  it("includes the error message text in the rendered output", () => {
    // Requirements: 6.6
    renderError("some error", container);
    expect(container.textContent).toContain("some error");
  });
});

// ---------------------------------------------------------------------------
// escapeHtml
// ---------------------------------------------------------------------------

describe("escapeHtml", () => {
  // 8.4 — escapes &, <, >, and "
  it('escapes &, <, >, and " correctly', () => {
    // Requirements: 6.6
    expect(escapeHtml('&<>"')).toBe("&amp;&lt;&gt;&quot;");
  });

  it("leaves safe characters unchanged", () => {
    expect(escapeHtml("hello world")).toBe("hello world");
  });

  it("escapes multiple occurrences of special characters", () => {
    expect(escapeHtml("a & b < c > d")).toBe("a &amp; b &lt; c &gt; d");
  });
});

// ---------------------------------------------------------------------------
// applyTheme
// ---------------------------------------------------------------------------

describe("applyTheme", () => {
  afterEach(() => {
    // Clean up dark class after each test
    document.body.classList.remove("dark");
  });

  // 8.5 — applyTheme(true) adds "dark" class to document.body
  it("applyTheme(true) adds the dark class to document.body", () => {
    // Requirements: 9.2
    applyTheme(true);
    expect(document.body.classList.contains("dark")).toBe(true);
  });

  // 8.6 — applyTheme(false) removes "dark" class from document.body
  it("applyTheme(false) removes the dark class from document.body", () => {
    // Requirements: 9.3
    // First add it, then remove it
    document.body.classList.add("dark");
    applyTheme(false);
    expect(document.body.classList.contains("dark")).toBe(false);
  });

  it("applyTheme(false) does not add the dark class when it was not present", () => {
    // Requirements: 9.3
    document.body.classList.remove("dark");
    applyTheme(false);
    expect(document.body.classList.contains("dark")).toBe(false);
  });
});

// ---------------------------------------------------------------------------
// initTheme
// ---------------------------------------------------------------------------

describe("initTheme", () => {
  afterEach(() => {
    localStorage.clear();
    document.body.classList.remove("dark");
  });

  // 8.7 — reads localStorage and calls applyTheme correctly
  it('applies dark theme when localStorage has "dark"', () => {
    // Requirements: 9.4
    localStorage.setItem("ai-code-assistant-theme", "dark");
    initTheme();
    expect(document.body.classList.contains("dark")).toBe(true);
  });

  it('removes dark theme when localStorage has "light"', () => {
    // Requirements: 9.4
    // Ensure dark is set first so we can verify it gets removed
    document.body.classList.add("dark");
    localStorage.setItem("ai-code-assistant-theme", "light");
    initTheme();
    expect(document.body.classList.contains("dark")).toBe(false);
  });
});
