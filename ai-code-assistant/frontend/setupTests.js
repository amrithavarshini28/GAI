/**
 * setupTests.js
 * -------------
 * Global test setup: stubs browser APIs that are unavailable in jsdom.
 * Runs before every test file via vitest.config.js `setupFiles`.
 */

// ---------------------------------------------------------------------------
// localStorage stub
// ---------------------------------------------------------------------------
// jsdom provides a basic localStorage, but we ensure it's always available
// and reset between tests by replacing it with a simple in-memory store.

const localStorageStore = {};

const localStorageMock = {
  getItem(key) {
    return Object.prototype.hasOwnProperty.call(localStorageStore, key)
      ? localStorageStore[key]
      : null;
  },
  setItem(key, value) {
    localStorageStore[key] = String(value);
  },
  removeItem(key) {
    delete localStorageStore[key];
  },
  clear() {
    Object.keys(localStorageStore).forEach((k) => delete localStorageStore[k]);
  },
  get length() {
    return Object.keys(localStorageStore).length;
  },
  key(index) {
    return Object.keys(localStorageStore)[index] ?? null;
  },
};

Object.defineProperty(globalThis, "localStorage", {
  value: localStorageMock,
  writable: true,
});

// ---------------------------------------------------------------------------
// navigator.clipboard stub
// ---------------------------------------------------------------------------

Object.defineProperty(globalThis.navigator, "clipboard", {
  value: {
    writeText: async () => Promise.resolve(),
    readText: async () => Promise.resolve(""),
  },
  writable: true,
  configurable: true,
});

// ---------------------------------------------------------------------------
// URL.createObjectURL / URL.revokeObjectURL stubs
// ---------------------------------------------------------------------------

globalThis.URL.createObjectURL = () => "blob:mock-url";
globalThis.URL.revokeObjectURL = () => {};
