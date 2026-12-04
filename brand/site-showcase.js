"use strict";
function selectSuiteTab(tab, focus = false) {
  const tabs = [...tab.parentElement.querySelectorAll("[role=tab]")];
  const suite = tab.closest(".dsl-showcase");
  const index = tabs.indexOf(tab);
  for (const option of tabs) {
    const active = option === tab;
    const panel = document.getElementById(option.getAttribute("aria-controls"));
    const changed = panel.hidden && active;
    option.tabIndex = active ? 0 : -1;
    option.setAttribute("aria-selected", String(active));
    panel.hidden = !active;
    panel.classList.toggle("is-entering", changed);
  }
  const next = tabs[(index + 1) % tabs.length];
  suite.querySelector(".suite-next span").textContent = index === tabs.length - 1
    ? "Back to SOC"
    : "Next: " + next.childNodes[next.childNodes.length - 1].textContent.trim();
  if (focus) tab.focus({preventScroll:true});
}
document.addEventListener("click", (event) => {
  const target = event.target;
  if (!(target instanceof Element)) return;
  const tab = target.closest(".suite-tabs [role=tab]");
  if (tab) return selectSuiteTab(tab);
  const next = target.closest(".suite-next");
  if (next) {
    const tabs = [...next.closest(".dsl-showcase").querySelectorAll("[role=tab]")];
    const current = tabs.findIndex(t => t.getAttribute("aria-selected") === "true");
    const upcoming = tabs[(current + 1) % tabs.length];
    selectSuiteTab(upcoming, true);
    const tabBox = upcoming.getBoundingClientRect();
    if (tabBox.top < 90 || tabBox.bottom > innerHeight) upcoming.scrollIntoView({block:"center"});
    return;
  }
  const row = target.closest(".suite-row");
  if (!row) return;
  const panel = row.closest(".suite-panel");
  for (const option of panel.querySelectorAll(".suite-row")) {
    option.setAttribute("aria-pressed", String(option === row));
  }
  panel.querySelector("[data-detail-title]").textContent = row.querySelector("strong").textContent;
  panel.querySelector("[data-detail-action]").textContent = row.dataset.action;
  const steps = row.dataset.trace.split(" → ").map(text => {
    const step = document.createElement("li");
    step.textContent = text;
    return step;
  });
  panel.querySelector("[data-detail-trace]").replaceChildren(...steps);
});
document.addEventListener("keydown", (event) => {
  const tab = event.target.closest(".suite-tabs [role=tab]");
  if (!tab || !["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key)) return;
  const tabs = [...tab.parentElement.querySelectorAll("[role=tab]")];
  const index = tabs.indexOf(tab);
  const move = event.key === "Home" ? 0 : event.key === "End" ? tabs.length - 1 :
    (index + (event.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length;
  event.preventDefault();
  selectSuiteTab(tabs[move], true);
});
