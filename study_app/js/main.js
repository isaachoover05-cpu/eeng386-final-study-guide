/* router + theme */
"use strict";
App.route = function () {
  if (App.cleanup) { try { App.cleanup(); } catch (e) { /* ignore */ } App.cleanup = null; }
  App.keyHandler = null;
  const parts = (location.hash || "#/dash").replace(/^#\/?/, "").split("/").filter(Boolean);
  const view = App.views[parts[0]] ? parts[0] : "dash";
  document.querySelectorAll("#nav a").forEach(a => a.classList.toggle("active", a.dataset.r === view));
  const root = document.getElementById("app");
  root.innerHTML = "";
  try { App.views[view](root, parts.slice(1)); }
  catch (err) { console.error(err); root.append(h("div", { class: "panel" }, h("h2", null, "Something went wrong"), h("pre", null, String(err && err.stack || err)))); }
  document.title = "EENG 386 Final — " + (document.querySelector(`#nav a[data-r="${view}"]`) || { textContent: "" }).textContent;
};
window.addEventListener("hashchange", App.route);
document.addEventListener("keydown", e => { if (App.keyHandler) App.keyHandler(e); });
document.getElementById("themeBtn").addEventListener("click", () => {
  const t = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", t);
  App.state.theme = t; App.save();
  if (App.onTheme) App.onTheme();
});
App.route();
