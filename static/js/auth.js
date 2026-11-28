/* Login page behaviour. The server re-validates everything on submit. */
(function () {
  "use strict";

  const showToast = window.UniGuide.showToast;
  const form = document.getElementById("loginForm");
  const emailInput = document.getElementById("email");
  const passwordInput = document.getElementById("password");
  const toggleButton = document.getElementById("togglePassword");

  if (toggleButton && passwordInput) {
    toggleButton.addEventListener("click", function () {
      const hidden = passwordInput.type === "password";
      passwordInput.type = hidden ? "text" : "password";
      toggleButton.setAttribute("aria-label", hidden ? "Hide password" : "Show password");
      const iconSpan = toggleButton.querySelector(".material-symbols-outlined");
      if (iconSpan) {
        iconSpan.textContent = hidden ? "visibility_off" : "visibility";
      } else {
        toggleButton.textContent = hidden ? "visibility_off" : "visibility";
      }
    });
  }

  const forgotBtn = document.getElementById("forgotBtn");
  if (forgotBtn) {
    forgotBtn.addEventListener("click", function () {
      const email = emailInput ? emailInput.value.trim() : "";
      if (!email) {
        showToast("Enter your email address first to continue with password recovery.");
        if (emailInput) emailInput.focus();
        return;
      }
      showToast("Demo only: no email provider is configured.");
    });
  }

  const createBtn = document.getElementById("createBtn");
  if (createBtn) {
    createBtn.addEventListener("click", function () {
      window.location.assign("/auth/register");
    });
  }

  // The form has `novalidate`, so these friendly messages replace the
  // browser's own validation bubbles.
  if (form && emailInput && passwordInput) {
    form.addEventListener("submit", function (event) {
      const email = emailInput.value.trim();
      if (!email || !emailInput.checkValidity()) {
        event.preventDefault();
        showToast("Please enter a valid email address.");
        emailInput.focus();
        return;
      }
      if (!passwordInput.value) {
        event.preventDefault();
        showToast("Please enter your password.");
        passwordInput.focus();
      }
    });
  }
})();
