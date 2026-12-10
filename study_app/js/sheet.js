/* Annotated equation sheet (+ cheat summary) */
"use strict";
App.views.sheet = function (root, args) {
  const which = args[0] === "cheat" && window.SHEET.cheat ? "cheat" : "sheet";
  root.append(h("div", { class: "tabs" },
    h("a", { href: "#/sheet", class: which === "sheet" ? "active" : "" }, "Annotated equation sheet"),
    window.SHEET.cheat ? h("a", { href: "#/sheet/cheat", class: which === "cheat" ? "active" : "" }, "One-page cheat summary") : null,
    h("button", { class: "btn small ghost", onclick: () => window.print() }, "Print")));
  const body = h("div", { class: "panel learn-body", id: "sheetBody", html: window.SHEET[which] });
  root.append(body);
  App.renderMath(body);
};
