"use strict";
document.addEventListener("click", (event) => {
  const tab = event.target.closest(".dsl-tabs [role=tab]");
  if (tab) selectPreviewTab(tab, false);
});
document.addEventListener("keydown", (event) => {
  const tab = event.target.closest(".dsl-tabs [role=tab]");
  if (!tab || !["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Home", "End"].includes(event.key)) return;
  const tabs = Array.from(tab.parentElement.querySelectorAll("[role=tab]"));
  const i = tabs.indexOf(tab);
  const target = event.key === "Home" ? 0 : event.key === "End" ? tabs.length - 1 :
    (i + (["ArrowRight", "ArrowDown"].includes(event.key) ? 1 : tabs.length - 1)) % tabs.length;
  event.preventDefault();
  selectPreviewTab(tabs[target], true);
});
function selectPreviewTab(tab, focus) {
  const preview = tab.closest(".dsl-showcase");
  for (const button of preview.querySelectorAll("[role=tab]")) {
    const active = button === tab;
    button.setAttribute("aria-selected", String(active));
    button.tabIndex = active ? 0 : -1;
    const panel = document.getElementById(button.getAttribute("aria-controls"));
    if (panel) panel.hidden = !active;
  }
  if (focus) tab.focus();
}
