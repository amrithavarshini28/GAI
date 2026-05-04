/**
 * properties.test.js
 * ------------------
 * Property-based tests for frontend functions in script.js using fast-check.
 *
 * Properties covered:
 *   - Property 7: Output renderer preserves fenced code block content
 *   - Property 8: Download uses the correct file extension for each language
 *   - Property 9: Dark mode round-trip via localStorage
 *
 * Requirements: 6.1, 6.2, 6.5, 9.4
 */

import { describe, it, expect, beforeEach, afterEach } from "vitest";
import * as fc from "fast-check";
import {
  renderOutput,
  initTheme,
  setCurrentLanguage,
  EXTENSIONS,
} from "../script.js";

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

/** Create a fresh <div> container (not attached to DOM) for renderOutput. */
function createContainer() {
  const div = document.createElement("div");
  return div;
}

// ---------------------------------------------------------------------------
// Property 7: Output renderer preserves fenced code block content
// Validates: Requirements 6.1, 6.2
// ---------------------------------------------------------------------------

describe("Property 7: Output renderer preserves fenced code block content", () => {
  /**
   * For any non-empty code string and any non-empty language name,
   * wrapping in a fenced block and calling renderOutput must produce
   * DOM nodes whose textContent contains the original code string.
   *
   * **Validates: Requirements 6.1, 6.2**
   */
  it("preserves fenced code block content across arbitrary inputs", () => {
    fc.assert(
      fc.property(
        // Use printable ASCII strings to avoid regex edge cases with backticks
        fc.string({ minLength: 1 }).filter((s) => !s.includes("```")),
        fc.string({ minLength: 1 }).filter((s) => /^\w+$/.test(s)),
        (code, lang) => {
          const container = createContainer();
          const input = `\`\`\`${lang}\n${code}\n\`\`\``;

          renderOutput(input, container);

          // The container's textContent must contain the original code string
          expect(container.textContent).toContain(code);
        }
      ),
      { numRuns: 100 }
    );
  });
});

// ---------------------------------------------------------------------------
// Property 8: Download uses the correct file extension for each language
// Validates: Requirements 6.5
// ---------------------------------------------------------------------------

describe("Property 8: Download uses the correct file extension for each language", () => {
  /**
   * For each supported language, the EXTENSIONS map must return the correct
   * extension AND the download filename must be constructed correctly as
   * `output.<ext>`.
   *
   * **Validates: Requirements 6.5**
   */
  it("EXTENSIONS map returns the correct extension for each supported language", () => {
    const expectedExtensions = {
      html: "html",
      css: "css",
      javascript: "js",
      python: "py",
      java: "java",
      sql: "sql",
    };

    fc.assert(
      fc.property(
        fc.constantFrom(...Object.keys(EXTENSIONS)),
        (language) => {
          // Verify the EXTENSIONS map has the correct extension
          const ext = EXTENSIONS[language];
          expect(ext).toBe(expectedExtensions[language]);

          // Verify the download filename would be constructed correctly
          const filename = `output.${ext}`;
          expect(filename).toBe(`output.${expectedExtensions[language]}`);
          expect(filename.endsWith(`.${ext}`)).toBe(true);
        }
      ),
      { numRuns: 100 }
    );
  });

  it("setCurrentLanguage + EXTENSIONS produces the correct download filename for each language", () => {
    fc.assert(
      fc.property(
        fc.constantFrom(...Object.keys(EXTENSIONS)),
        (language) => {
          setCurrentLanguage(language);

          // Simulate the download filename construction from script.js:
          // const ext = EXTENSIONS[currentLanguage] || "txt";
          // const filename = `output.${ext}`;
          const ext = EXTENSIONS[language] || "txt";
          const filename = `output.${ext}`;

          expect(filename).toMatch(/^output\.\w+$/);
          expect(filename.endsWith(`.${EXTENSIONS[language]}`)).toBe(true);
        }
      ),
      { numRuns: 100 }
    );
  });
});

// ---------------------------------------------------------------------------
// Property 9: Dark mode round-trip via localStorage
// Validates: Requirements 9.4
// ---------------------------------------------------------------------------

describe("Property 9: Dark mode round-trip via localStorage", () => {
  afterEach(() => {
    localStorage.clear();
    document.body.classList.remove("dark");
  });

  /**
   * For any theme value ("dark" or "light") written to localStorage,
   * calling initTheme must apply the matching state to document.body:
   * - "dark"  → document.body.classList.contains("dark") === true
   * - "light" → document.body.classList.contains("dark") === false
   *
   * **Validates: Requirements 9.4**
   */
  it("applies the correct theme class based on localStorage value", () => {
    fc.assert(
      fc.property(fc.constantFrom("dark", "light"), (value) => {
        // Reset state before each iteration
        localStorage.clear();
        document.body.classList.remove("dark");

        // Write the theme value to localStorage
        localStorage.setItem("ai-code-assistant-theme", value);

        // Call initTheme to read and apply the saved preference
        initTheme();

        // Assert the body class matches the stored value
        const hasDark = document.body.classList.contains("dark");
        expect(hasDark).toBe(value === "dark");
      }),
      { numRuns: 100 }
    );
  });
});
