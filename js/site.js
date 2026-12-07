"use strict";
(() => {
  const lang = document.documentElement.lang === "en" ? "en" : "pt";
  const root = document.documentElement;
  function read(key) { try { return localStorage.getItem(key); } catch (_) { return null; } }
  function write(key, value) { try { localStorage.setItem(key, value); } catch (_) {} }
  const preferred = read("fpf-language");
  if (location.pathname === "/" && preferred === "en") { location.replace("/en/" + location.hash); return; }
  document.querySelectorAll("[data-language]").forEach(link => {
    link.addEventListener("click", () => {
      write("fpf-language", link.dataset.language);
      if (location.hash) link.href = link.getAttribute("href").split("#")[0] + location.hash;
    });
  });
  const theme = document.getElementById("theme");
  const saved = read("fpf-theme");
  if (saved === "light" || saved === "dark") root.dataset.theme = saved;
  theme.hidden = false;
  theme.addEventListener("click", () => {
    const active = root.dataset.theme || (matchMedia("(prefers-color-scheme:light)").matches ? "light" : "dark");
    root.dataset.theme = active === "light" ? "dark" : "light";
    write("fpf-theme", root.dataset.theme);
  });
  const form = document.getElementById("terminal-form");
  const input = document.getElementById("terminal-input");
  const output = document.getElementById("terminal-output");
  const messages = lang === "en" ? {
    help:"Available: help, whoami, projects, skills, clear",
    whoami:"Fernanda Pereira Ferreira — Software Engineering | Architecture & AI",
    projects:"techManage · E-commerce · ProductAPI · gerenciador · FatorR",
    skills:"Java · Spring Boot · REST · SQL · Testing · Architecture · AI",
    unknown:"Unknown command. Type help."
  } : {
    help:"Disponíveis: help, whoami, projects, skills, clear",
    whoami:"Fernanda Pereira Ferreira — Engenharia de Software | Arquitetura e IA",
    projects:"techManage · E-commerce · ProductAPI · gerenciador · FatorR",
    skills:"Java · Spring Boot · REST · SQL · Testes · Arquitetura · IA",
    unknown:"Comando desconhecido. Digite help."
  };
  form.hidden = false;
  form.addEventListener("submit", event => {
    event.preventDefault();
    const command = input.value.trim().toLowerCase();
    if (!command) return;
    input.value = "";
    if (command === "clear") { output.textContent = ""; return; }
    const response = Object.prototype.hasOwnProperty.call(messages, command) && command !== "unknown" ? messages[command] : messages.unknown;
    // Only plain text. Never evaluate input or inject HTML.
    output.textContent = (output.textContent + "\n$ " + command + "\n" + response).slice(-6000);
  });
})();
