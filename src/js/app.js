(function () {
  "use strict";

  var LANG_KEY = "lang";
  var CONTACT_EMAIL = "d_sulubekov@kbtu.kz";
  var LANGS = ["kk", "ru", "en"];
  var currentLang = "en";

  function storedLang() {
    try {
      var v = window.localStorage.getItem(LANG_KEY);
      return LANGS.indexOf(v) > -1 ? v : null;
    } catch (e) {
      return null;
    }
  }

  function saveLang(lang) {
    try {
      window.localStorage.setItem(LANG_KEY, lang);
    } catch (e) { /* storage unavailable: language just won't persist */ }
  }

  function t(key) {
    var dict = window.I18N[currentLang] || {};
    return dict[key] || window.I18N.en[key] || key;
  }

  function applyLang(lang) {
    currentLang = LANGS.indexOf(lang) > -1 ? lang : "en";

    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      var key = el.getAttribute("data-i18n");
      var text = t(key);
      var attr = el.getAttribute("data-i18n-attr");
      if (attr) {
        el.setAttribute(attr, text);
      } else {
        el.textContent = text;
      }
    }

    document.documentElement.lang = currentLang;

    var page = document.body.getAttribute("data-page");
    if (page) {
      document.title = t("title." + page);
      var meta = document.getElementById("meta-description");
      if (meta) {
        meta.setAttribute("content", t("meta." + page));
      }
    }

    var buttons = document.querySelectorAll("[data-lang]");
    for (var j = 0; j < buttons.length; j++) {
      var active = buttons[j].getAttribute("data-lang") === currentLang;
      buttons[j].setAttribute("aria-pressed", active ? "true" : "false");
    }
  }

  function initialLang() {
    var fromUrl = new URLSearchParams(window.location.search).get("lang");
    if (fromUrl && LANGS.indexOf(fromUrl) > -1) {
      saveLang(fromUrl);
      return fromUrl;
    }
    return storedLang() || "en";
  }

  function setLang(lang) {
    applyLang(lang);
    saveLang(currentLang);
  }

  // Language buttons (present on every page, outside the mobile menu)
  var langButtons = document.querySelectorAll("[data-lang]");
  for (var i = 0; i < langButtons.length; i++) {
    langButtons[i].addEventListener("click", function () {
      setLang(this.getAttribute("data-lang"));
    });
  }

  // Mobile menu
  var menuButton = document.querySelector('[data-testid="menu"]');
  var nav = document.getElementById("site-nav");
  if (menuButton && nav) {
    menuButton.addEventListener("click", function () {
      var isOpen = nav.classList.toggle("open");
      menuButton.setAttribute("aria-expanded", isOpen ? "true" : "false");
    });
    // Escape closes the open menu and returns focus to the button
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open");
        menuButton.setAttribute("aria-expanded", "false");
        menuButton.focus();
      }
    });
  }

  // Contact form: validate empty fields, then open a mailto link
  var form = document.getElementById("contact-form");
  if (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();

      var name = document.getElementById("field-name").value.trim();
      var message = document.getElementById("field-message").value.trim();
      var nameError = document.getElementById("error-name");
      var messageError = document.getElementById("error-message");

      var nameField = document.getElementById("field-name");
      var messageField = document.getElementById("field-message");

      // show or hide each error and mark the field for screen readers
      nameError.hidden = !!name;
      nameField.setAttribute("aria-invalid", name ? "false" : "true");
      messageError.hidden = !!message;
      messageField.setAttribute("aria-invalid", message ? "false" : "true");

      if (!name) { nameField.focus(); return; }
      if (!message) { messageField.focus(); return; }

      var subject = t("form.legend") + " — " + name;
      window.location.href =
        "mailto:" + CONTACT_EMAIL +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(message);
    });
  }

  // Copy the email address (manual test: on one phone mailto opened a taxi app instead of mail)
  var copyButton = document.getElementById("copy-email");
  var copyStatus = document.getElementById("copy-status");
  if (copyButton && copyStatus) {
    copyButton.addEventListener("click", function () {
      function done() { copyStatus.textContent = t("copy.done"); }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(CONTACT_EMAIL).then(done, function () { window.prompt("", CONTACT_EMAIL); });
      } else {
        window.prompt("", CONTACT_EMAIL);
      }
    });
  }

  applyLang(initialLang());
})();
