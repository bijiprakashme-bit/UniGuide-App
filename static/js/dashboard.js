/* Dashboard and module-page behaviour. Navigation itself is plain links. */
(function () {
  "use strict";

  const showToast = window.UniGuide.showToast;

  // Mobile sidebar open/close.
  const menuButton = document.getElementById("menuBtn");
  const sidebar = document.getElementById("sidebar");
  menuButton.addEventListener("click", function () {
    const open = sidebar.classList.toggle("open");
    menuButton.setAttribute("aria-expanded", String(open));
  });

  // Global search: Enter jumps to the first navigation item whose name matches.
  document.getElementById("globalSearch").addEventListener("keydown", function (event) {
    if (event.key !== "Enter") return;
    const query = event.target.value.trim().toLowerCase();
    if (!query) return;
    const links = Array.from(document.querySelectorAll("#navList [data-nav-name]"));
    const match = links.find(function (link) {
      return link.dataset.navName.toLowerCase().includes(query);
    });
    if (match) {
      window.location.assign(match.href);
    } else {
      showToast("No matching section found. Try housing, events, groceries or community.");
    }
  });

  // Module capability cards (placeholder actions).
  document.addEventListener("click", function (event) {
    const card = event.target.closest("[data-capability]");
    if (card) {
      showToast(card.dataset.capability + " — demo action; backend not connected yet.");
    }
  });

  // Dashboard checklist (not persisted: demo only).
  const tasks = document.getElementById("tasks");
  if (tasks) {
    tasks.addEventListener("change", function (event) {
      if (event.target.matches("input[type='checkbox']")) {
        showToast(event.target.checked ? "Task marked complete." : "Task marked incomplete.");
      }
    });
    document.getElementById("resetTasks").addEventListener("click", function () {
      tasks.querySelectorAll("input[type='checkbox']").forEach(function (box) {
        box.checked = false;
      });
      showToast("Your demo checklist has been reset.");
    });
  }
})();
