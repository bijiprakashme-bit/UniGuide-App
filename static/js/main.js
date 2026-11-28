/* Shared behaviour: toast notifications. Loaded on every page. */
(function () {
  "use strict";

  const toast = document.getElementById("toast");
  let toastTimer;

  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.remove("hidden");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () {
      toast.classList.add("hidden");
    }, 3200);
  }

  window.UniGuide = Object.assign(window.UniGuide || {}, { showToast: showToast });

  // Any element with data-toast="..." shows that message when clicked.
  document.addEventListener("click", function (event) {
    const trigger = event.target.closest("[data-toast]");
    if (trigger) showToast(trigger.dataset.toast);
  });

  // Message passed from the server (sign-in/out confirmation, form errors).
  if (toast && toast.dataset.initialToast) {
    showToast(toast.dataset.initialToast);
  }

  // Prevent copying / cutting / context-menu on page content (allow inside form inputs)
  function isEditableTarget(target) {
    return target && (target.tagName === "INPUT" || target.tagName === "TEXTAREA");
  }

  document.addEventListener("copy", function (e) {
    if (!isEditableTarget(e.target)) {
      e.preventDefault();
      showToast("Copying text is disabled on this site.");
    }
  });

  document.addEventListener("cut", function (e) {
    if (!isEditableTarget(e.target)) e.preventDefault();
  });

  document.addEventListener("contextmenu", function (e) {
    if (!isEditableTarget(e.target)) e.preventDefault();
  });

  document.addEventListener("selectstart", function (e) {
    if (!isEditableTarget(e.target)) e.preventDefault();
  });

  document.addEventListener("keydown", function (e) {
    if ((e.ctrlKey || e.metaKey) && !isEditableTarget(e.target)) {
      const k = (e.key || "").toLowerCase();
      if (k === "c" || k === "x" || k === "a" || k === "u") {
        e.preventDefault();
      }
    }
  });
})();
