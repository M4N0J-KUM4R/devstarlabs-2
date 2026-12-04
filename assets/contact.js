"use strict";
const form = document.querySelector("#enquiry");
const output = document.querySelector("#brief-output");
const brief = document.querySelector("#brief");
const status = document.querySelector("#contact-status");
const copyButton = document.querySelector("#copy-brief");
const emailButton = document.querySelector("#email-brief");
const businessEmail = form.dataset.email;
const topic = new URLSearchParams(location.search).get("topic");
const service = form.elements.namedItem("service");
if (Array.from(service.options).some((option) => option.value === topic)) service.value = topic;

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const entries = new FormData(form);
  const name = String(entries.get("name")).trim();
  const organization = String(entries.get("organization")).trim();
  const details = String(entries.get("details")).trim();
  if (!name || !details) {
    output.hidden = true;
    const field = form.elements.namedItem(!name ? "name" : "details");
    field.focus();
    status.textContent = "Enter your name and what you need before preparing a brief.";
    return;
  }
  const subject = "DevStarLabs enquiry: " + service.selectedOptions[0].textContent;
  brief.value = [
    subject, "", "Name: " + name, organization && "Organization: " + organization,
    "Reply email: " + entries.get("email"), "", details
  ].filter((line, index) => line || index === 1 || index === 5).join("\n");
  if (businessEmail && emailButton) {
    emailButton.href = "mailto:" + businessEmail + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(brief.value);
  }
  output.hidden = false;
  brief.focus();
  status.textContent = "Brief prepared. It has not been sent.";
});
copyButton.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(brief.value);
    status.textContent = "Copied to your clipboard. Nothing has been sent.";
  } catch {
    brief.focus();
    brief.select();
    status.textContent = "Select Copy in your browser to copy the brief. Nothing has been sent.";
  }
});

document.querySelector("#enquiry-fields").disabled = false;
