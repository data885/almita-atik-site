/* Almita Atık Yönetimi
   TODO: CONTACT_EMAIL — inbox address, or leave empty and set FORMSPREE_ID.
   TODO: FORMSPREE_ID — id only, from https://formspree.io/f/FORMSPREE_ID
   TODO: WHATSAPP_E164 — digits only, country code, no plus. Example shape: 90XXXXXXXXXX
*/
(function () {
  var CONTACT_EMAIL = "info@ensomatech.com";
  var FORMSPREE_ID = "";
  var WHATSAPP_E164 = "905333058672";

  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");

  function setNav(open) {
    if (!nav || !toggle) return;
    nav.classList.toggle("is-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    document.body.style.overflow = open ? "hidden" : "";
  }

  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = !nav.classList.contains("is-open");
      setNav(open);
      if (open) {
        var first = nav.querySelector("a, button");
        if (first) first.focus();
      }
    });
    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) setNav(false);
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("is-open")) {
        setNav(false);
        toggle.focus();
      }
    });
  }

  document.querySelectorAll("[data-year]").forEach(function (node) {
    node.textContent = String(new Date().getFullYear());
  });

  var whatsapp = document.querySelector("[data-whatsapp]");
  if (whatsapp && /^[0-9]{8,15}$/.test(WHATSAPP_E164)) {
    whatsapp.href = "https://wa.me/" + WHATSAPP_E164;
    whatsapp.classList.remove("wa--todo");
    var ready = whatsapp.getAttribute("data-ready-label");
    if (ready) whatsapp.setAttribute("aria-label", ready);
    whatsapp.removeAttribute("title");
  }

  var emailReady = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(CONTACT_EMAIL);
  var formspreeReady = /^[A-Za-z0-9]+$/.test(FORMSPREE_ID);

  document.querySelectorAll("form[data-steps]").forEach(function (form) {
    var steps = Array.prototype.slice.call(form.querySelectorAll("[data-step]"));
    var index = 0;
    var bar = form.querySelector("[data-progress]");
    var label = form.querySelector("[data-step-label]");
    var next = form.querySelector("[data-next]");
    var back = form.querySelector("[data-back]");
    var send = form.querySelector("[data-send]");
    function show() {
      steps.forEach(function (step, i) { step.hidden = i !== index; });
      if (bar) bar.style.width = ((index + 1) / steps.length * 100) + "%";
      if (label) label.textContent = (index + 1) + " / " + steps.length;
      if (back) back.hidden = index === 0;
      if (next) next.hidden = index === steps.length - 1;
      if (send) send.hidden = index !== steps.length - 1;
    }
    function valid() {
      var fields = steps[index].querySelectorAll("input, select, textarea");
      for (var i = 0; i < fields.length; i++) {
        if (!fields[i].checkValidity()) {
          fields[i].reportValidity();
          return false;
        }
      }
      return true;
    }
    if (next) next.addEventListener("click", function () { if (valid()) { index += 1; show(); } });
    if (back) back.addEventListener("click", function () { index = Math.max(0, index - 1); show(); });
    show();
  });

  document.querySelectorAll("[data-contact-form]").forEach(function (form) {
    var banner = form.parentElement.querySelector("[data-contact-todo]") || document.querySelector("[data-contact-todo]");
    if (formspreeReady) {
      form.action = "https://formspree.io/f/" + FORMSPREE_ID;
      form.method = "POST";
      if (banner) banner.hidden = true;
    } else if (emailReady && banner) {
      banner.hidden = true;
    }
    form.addEventListener("submit", function (event) {
      if (formspreeReady) return;
      event.preventDefault();
      var status = form.querySelector("[data-form-status]");
      if (!emailReady) {
        if (status) status.textContent = status.getAttribute("data-todo") || "";
        if (banner) {
          banner.hidden = false;
          banner.focus();
        }
        return;
      }
      var data = new FormData(form);
      var lines = [];
      data.forEach(function (value, key) {
        if (String(key).charAt(0) === "_") return;
        lines.push(key + ": " + String(value).trim());
      });
      var subject = String(data.get("_subject") || "Almita Atık Yönetimi");
      window.location.href = "mailto:" + CONTACT_EMAIL + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
    });
  });

  var checkData = document.getElementById("check-data");
  var checkRoot = document.getElementById("check-tool");
  if (checkData && checkRoot) {
    var pack = JSON.parse(checkData.textContent);
    var form = document.createElement("form");
    form.className = "tool";
    form.setAttribute("novalidate", "");
    pack.questions.forEach(function (q) {
      var set = document.createElement("fieldset");
      var legend = document.createElement("legend");
      legend.textContent = q.legend;
      set.appendChild(legend);
      var choices = document.createElement("div");
      choices.className = "choice";
      q.options.forEach(function (opt, index) {
        var id = q.id + "-" + opt.id;
        var label = document.createElement("label");
        label.setAttribute("for", id);
        var input = document.createElement("input");
        input.type = "radio";
        input.name = q.id;
        input.id = id;
        input.value = opt.id;
        if (index === 0) input.required = true;
        label.appendChild(input);
        label.appendChild(document.createTextNode(opt.label));
        choices.appendChild(label);
      });
      set.appendChild(choices);
      form.appendChild(set);
    });
    var button = document.createElement("button");
    button.className = "btn";
    button.type = "submit";
    button.textContent = pack.submit;
    form.appendChild(button);
    var out = document.createElement("div");
    out.className = "results";
    out.hidden = true;
    out.setAttribute("role", "region");
    out.setAttribute("aria-live", "polite");
    checkRoot.appendChild(form);
    checkRoot.appendChild(out);
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var data = new FormData(form);
      var type = String(data.get("type") || "");
      var haz = String(data.get("haz") || "");
      var qty = String(data.get("qty") || "");
      var medical = String(data.get("medical") || "");
      var contractor = String(data.get("contractor") || "");
      var zero = String(data.get("zero") || "");
      var items = [pack.results.base];
      if (haz === "yes") items.push(pack.results.haz);
      if (haz === "yes" && qty === "over") items.push(pack.results.permit);
      if (haz === "no") items.push(pack.results.nonhaz);
      if (haz === "unknown" || qty === "unknown") items.push(pack.results.unknown);
      if (medical === "yes") items.push(pack.results.medical);
      if (contractor === "yes") items.push(pack.results.contractor);
      if (zero === "yes") items.push(pack.results.zero);
      if (type === "muni" || type === "osb") items.push(pack.results.public);
      out.innerHTML = "";
      var title = document.createElement("h2");
      title.textContent = pack.resultsTitle;
      out.appendChild(title);
      var note = document.createElement("p");
      note.textContent = pack.disclaimer;
      out.appendChild(note);
      var list = document.createElement("ul");
      items.forEach(function (text) {
        var li = document.createElement("li");
        li.textContent = text;
        list.appendChild(li);
      });
      out.appendChild(list);
      var more = document.createElement("p");
      var link = document.createElement("a");
      link.href = pack.assessHref;
      link.className = "btn";
      link.textContent = pack.assessLabel;
      more.appendChild(link);
      out.appendChild(more);
      out.hidden = false;
      out.focus();
    });
  }

  var calData = document.getElementById("cal-data");
  var calRoot = document.getElementById("cal-tool");
  if (calData && calRoot) {
    var cal = JSON.parse(calData.textContent);
    var now = new Date();
    var year = now.getFullYear();
    var marchEnd = new Date(year, 2, 31, 23, 59, 59);
    var open = now <= marchEnd;
    var subjectYear = open ? year - 1 : year;
    var from = open ? new Date(year, 0, 1) : new Date(year + 1, 0, 1);
    var to = open ? new Date(year, 2, 31) : new Date(year + 1, 2, 31);
    var fmt = new Intl.DateTimeFormat(cal.locale, { day: "numeric", month: "long", year: "numeric" });
    var banner = document.createElement("p");
    banner.className = "note";
    var template = open ? cal.windowOpen : cal.windowNext;
    banner.textContent = template
      .replace("{from}", fmt.format(from))
      .replace("{to}", fmt.format(to))
      .replace("{year}", String(subjectYear));
    calRoot.appendChild(banner);
    var list = document.createElement("div");
    list.className = "cal";
    cal.items.forEach(function (item) {
      var art = document.createElement("article");
      var h = document.createElement("h2");
      h.textContent = item.title;
      var when = document.createElement("p");
      when.className = "when";
      when.textContent = item.when;
      var rule = document.createElement("p");
      rule.textContent = item.rule;
      var src = document.createElement("p");
      src.className = "fine";
      src.textContent = item.source;
      art.appendChild(h);
      art.appendChild(when);
      art.appendChild(rule);
      art.appendChild(src);
      list.appendChild(art);
    });
    calRoot.appendChild(list);
  }

  var tickerRoot = document.querySelector("[data-sector-ticker]");
  if (tickerRoot) {
    var tickerBtn = tickerRoot.querySelector("[data-ticker-toggle]");
    var tickerPaused = false;
    function syncTicker() {
      tickerRoot.classList.toggle("is-paused", tickerPaused);
      if (!tickerBtn) return;
      var pIcon = tickerBtn.querySelector("[data-icon-pause]");
      var rIcon = tickerBtn.querySelector("[data-icon-play]");
      if (pIcon) pIcon.hidden = tickerPaused;
      if (rIcon) rIcon.hidden = !tickerPaused;
      var lbl = tickerBtn.getAttribute(tickerPaused ? "data-play-label" : "data-pause-label");
      if (lbl) tickerBtn.setAttribute("aria-label", lbl);
    }
    if (tickerBtn) {
      tickerBtn.addEventListener("click", function () {
        tickerPaused = !tickerPaused;
        syncTicker();
      });
    }
  }
})();
