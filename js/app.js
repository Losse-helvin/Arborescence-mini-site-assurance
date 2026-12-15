/* -------------------------------------------------------------------------
   Comparateur Pro — interactions
   Menu, formulaire de demande, diagnostic en 4 étapes.
   L'envoi est simulé : submitLead() est l'unique point d'intégration.
   ------------------------------------------------------------------------- */
(function () {
  "use strict";

  var DATA = window.ASSURANCE_DATA || {};
  var PAGE = document.body.dataset.page || "";
  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  /* ---------------------------------------------------------------------
     Menu principal
     --------------------------------------------------------------------- */
  var mega = $("#mega-menu");
  var triggers = $$("[data-menu-trigger]");
  var mobileClose = $("#mega-close");
  var menuPanels = mega ? $$("[data-menu-panel]", mega) : [];
  var menuSelects = mega ? $$("[data-menu-select]", mega) : [];
  var activeMenuSection = "";
  var lastMenuTrigger = null;

  function selectMenuSection(sectionId) {
    if (!mega) return;
    activeMenuSection = sectionId || (menuPanels[0] && menuPanels[0].dataset.menuPanel) || "";
    menuPanels.forEach(function (panel) {
      panel.hidden = panel.dataset.menuPanel !== activeMenuSection;
    });
    menuSelects.forEach(function (button) {
      button.setAttribute("aria-pressed", button.dataset.menuSelect === activeMenuSection ? "true" : "false");
    });
  }

  function setMenu(open, returnFocus, sectionId, focusMenu) {
    if (!mega) return;
    if (open) {
      mega.hidden = false;
      if (sectionId) selectMenuSection(sectionId);
      else if (!activeMenuSection) selectMenuSection("");
      triggers.forEach(function (t) {
        var expanded = !t.dataset.menuSection || t.dataset.menuSection === activeMenuSection;
        t.setAttribute("aria-expanded", expanded ? "true" : "false");
      });
      if (focusMenu) {
        var first = mega.querySelector("[data-menu-select], a, button");
        if (first) first.focus({ preventScroll: true });
      }
    } else {
      mega.hidden = true;
      triggers.forEach(function (t) { t.setAttribute("aria-expanded", "false"); });
      if (returnFocus && document.activeElement && mega.contains(document.activeElement)) {
        var trigger = lastMenuTrigger || $(".menu-toggle") || triggers[0];
        if (trigger) trigger.focus({ preventScroll: true });
      }
    }
  }

  triggers.forEach(function (trigger) {
    trigger.addEventListener("click", function (event) {
      event.preventDefault();
      var sectionId = trigger.dataset.menuSection || "";
      lastMenuTrigger = trigger;
      if (mega && !mega.hidden && (!sectionId || sectionId === activeMenuSection)) {
        setMenu(false, false);
      } else {
        setMenu(true, false, sectionId, true);
      }
    });
  });

  menuSelects.forEach(function (button) {
    button.addEventListener("click", function () {
      selectMenuSection(button.dataset.menuSelect);
      triggers.forEach(function (t) {
        t.setAttribute("aria-expanded", t.dataset.menuSection === activeMenuSection ? "true" : "false");
      });
    });
  });

  if (mobileClose) {
    mobileClose.addEventListener("click", function () { setMenu(false, true); });
  }

  document.addEventListener("click", function (event) {
    if (!mega || mega.hidden) return;
    if (mega.contains(event.target)) return;
    if (event.target.closest && event.target.closest(".site-header")) return;
    setMenu(false, false);
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && mega && !mega.hidden) {
      setMenu(false, true);
    }
  });

  mega && mega.addEventListener("click", function (event) {
    if (event.target.closest("a")) setMenu(false, false);
  });

  /* ---------------------------------------------------------------------
     Validation partagée
     --------------------------------------------------------------------- */
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function fieldValue(form, name) {
    var el = form.elements[name];
    if (!el) return "";
    if (el.type === "checkbox") return el.checked;
    if (el.type === "radio") {
      var checked = form.querySelector('input[name="' + name + '"]:checked');
      return checked ? checked.value : "";
    }
    return el.value.trim();
  }

  function setFieldError(field, message) {
    if (!field) return;
    var wrap = field.closest(".field");
    var error = wrap ? wrap.querySelector(".field__error") : null;
    if (wrap) wrap.classList.add("is-invalid");
    field.setAttribute("aria-invalid", "true");
    if (error) error.textContent = message || "Ce champ est requis.";
  }

  function clearFieldError(field) {
    if (!field) return;
    var wrap = field.closest(".field");
    var error = wrap ? wrap.querySelector(".field__error") : null;
    if (wrap) wrap.classList.remove("is-invalid");
    field.removeAttribute("aria-invalid");
    if (error) error.textContent = "";
  }

  function clearErrors(form) {
    $$(".field.is-invalid", form).forEach(function (wrap) {
      wrap.classList.remove("is-invalid");
      var field = wrap.querySelector("input, select, textarea");
      if (field) field.removeAttribute("aria-invalid");
      var error = wrap.querySelector(".field__error");
      if (error) error.textContent = "";
    });
    $$(".consent.is-invalid, .checkgroup--needs.is-invalid", form).forEach(function (group) {
      group.classList.remove("is-invalid");
    });
    var summary = form.querySelector(".form-error");
    if (summary) summary.hidden = true;
    form.removeAttribute("aria-invalid");
  }

  function showErrorSummary(form, messages) {
    var summary = form.querySelector(".form-error");
    if (!summary) return;
    summary.innerHTML = "";
    var strong = document.createElement("strong");
    strong.textContent = "Veuillez vérifier " + messages.length + " point" + (messages.length > 1 ? "s" : "");
    summary.appendChild(strong);
    var list = document.createElement("ul");
    messages.forEach(function (message) {
      var li = document.createElement("li");
      li.textContent = message;
      list.appendChild(li);
    });
    summary.appendChild(list);
    summary.hidden = false;
  }

  function validateLead(form, includeContact) {
    var messages = [];
    var activity = form.elements.activite;
    var effectif = form.elements.effectif;
    var besoin = form.elements.besoin;
    var name = form.elements.nom;
    var email = form.elements.email;
    var phone = form.elements.telephone;
    var consent = form.elements.consent;
    if (includeContact === undefined) includeContact = form.dataset.stage === "contact";

    if (activity && (activity.value.trim().length < 3 || activity.value.length > 160)) {
      setFieldError(activity, "Indiquez l'activité (3 caractères minimum).");
      messages.push("L'activité est incomplète.");
    } else if (activity) clearFieldError(activity);

    if (effectif && !effectif.value) {
      setFieldError(effectif, "Choisissez une tranche d'effectif.");
      messages.push("L'effectif n'est pas renseigné.");
    } else if (effectif) clearFieldError(effectif);

    if (besoin && !besoin.value) {
      setFieldError(besoin, "Choisissez le besoin principal.");
      messages.push("Le besoin principal n'est pas renseigné.");
    } else if (besoin) clearFieldError(besoin);

    if (includeContact) {
      if (name && (name.value.trim().length < 2 || name.value.length > 120)) {
        setFieldError(name, "Indiquez votre nom.");
        messages.push("Le nom est incomplet.");
      } else if (name) clearFieldError(name);

      if (email && !EMAIL.test(email.value.trim())) {
        setFieldError(email, "Saisissez une adresse e-mail valide.");
        messages.push("L'e-mail est invalide.");
      } else if (email) clearFieldError(email);

      if (phone && phone.value.trim() && !/^[0-9+() .\-]{7,}$/.test(phone.value.trim())) {
        setFieldError(phone, "Saisissez un numéro de téléphone valide.");
        messages.push("Le téléphone est invalide.");
      } else if (phone) clearFieldError(phone);

      if (consent && !consent.checked) {
        var wrap = consent.closest(".consent");
        if (wrap) wrap.classList.add("is-invalid");
        messages.push("Le consentement est requis.");
      } else if (consent) {
        var consentWrap = consent.closest(".consent");
        if (consentWrap) consentWrap.classList.remove("is-invalid");
      }
    }

    if (messages.length) {
      showErrorSummary(form, messages);
      var firstInvalid = form.querySelector(".field.is-invalid input, .field.is-invalid select, .consent.is-invalid input");
      if (firstInvalid) firstInvalid.focus({ preventScroll: false });
      return false;
    }
    clearErrors(form);
    return true;
  }

  function revealLeadContact(form) {
    var contact = $("[data-contact-step]", form);
    var title = $("#demande-title", form);
    if (!contact) return false;
    contact.hidden = false;
    form.dataset.stage = "contact";
    if (title) title.textContent = "Fiche de demande · 2/2";
    var first = form.elements.nom;
    if (first) {
      first.focus({ preventScroll: true });
      first.scrollIntoView({ block: "center", behavior: reduceMotion ? "auto" : "smooth" });
    }
    return true;
  }

  /* ---------------------------------------------------------------------
     Envoi simulé
     --------------------------------------------------------------------- */
  function makeReference() {
    var stamp = Date.now().toString(36).slice(-4).toUpperCase();
    return "CP-" + stamp;
  }

  async function submitLead(payload) {
    // Point d'intégration : remplacer ce corps par un appel réseau.
    if (typeof window.__SUBMIT_LEAD_HANDLER === "function") {
      return window.__SUBMIT_LEAD_HANDLER(payload);
    }
    await new Promise(function (resolve) { setTimeout(resolve, 650); });
    return { ok: true, reference: makeReference(), simulated: true };
  }

  function payloadFrom(form) {
    var payload = {
      page: PAGE,
      url: window.location.pathname,
      journey: form.dataset.journey || "lead",
      activite: fieldValue(form, "activite"),
      effectif: fieldValue(form, "effectif"),
      besoin: fieldValue(form, "besoin"),
      nom: fieldValue(form, "nom"),
      email: fieldValue(form, "email"),
      telephone: fieldValue(form, "telephone"),
      localType: fieldValue(form, "localType"),
      consent: fieldValue(form, "consent") === true,
      needs: $$("input[name='need']:checked", form).map(function (el) { return el.value; }),
      complementary: $$("input[name='complementary']:checked", form).map(function (el) { return el.value; }),
      statut: fieldValue(form, "statut"),
    };
    if (!payload.besoin && payload.needs.length) payload.besoin = payload.needs.join(", ");
    return payload;
  }

  function showLeadSuccess(form, result) {
    var status = form.querySelector(".form-status");
    if (!status) return;
    status.hidden = false;
    status.innerHTML = "";
    var box = document.createElement("div");
    box.className = "form-status__box form-status__box--ink";

    var stamp = document.createElement("span");
    stamp.className = "stamp stamp--yellow";
    stamp.textContent = "Demande enregistrée";
    box.appendChild(stamp);

    var title = document.createElement("h3");
    title.textContent = "Votre demande a bien été reçue.";
    box.appendChild(title);

    var p = document.createElement("p");
    p.textContent = "Référence de démonstration : " + result.reference + ". Le parcours continue auprès de l'assureur partenaire sélectionné.";
    box.appendChild(p);

    var note = document.createElement("p");
    note.className = "form-note";
    note.textContent = "Simulation : submitLead() est branché ici ; aucun envoi réseau n'a été effectué dans cette maquette.";
    box.appendChild(note);

    var edit = document.createElement("button");
    edit.type = "button";
    edit.className = "btn btn--ghost btn--small";
    edit.textContent = "Modifier ma demande";
    edit.addEventListener("click", function () {
      status.hidden = true;
      status.innerHTML = "";
      var submit = form.querySelector(".btn--submit");
      if (submit) {
        submit.disabled = false;
        submit.removeAttribute("aria-disabled");
        submit.removeAttribute("aria-busy");
      }
      var first = form.querySelector("input, select");
      if (first) first.focus();
    });
    box.appendChild(edit);

    status.appendChild(box);
    var submit = form.querySelector(".btn--submit");
    if (submit) {
      submit.disabled = true;
      submit.setAttribute("aria-disabled", "true");
    }
    status.scrollIntoView({ block: "nearest", behavior: reduceMotion ? "auto" : "smooth" });
  }

  async function handleLeadSubmit(form) {
    if (form.dataset.busy === "true") return;
    if (form.dataset.stage !== "contact") {
      if (validateLead(form, false)) revealLeadContact(form);
      return;
    }
    form.dataset.busy = "true";
    var succeeded = false;
    var submit = form.querySelector(".btn--submit");
    var label = submit ? submit.dataset.label || submit.textContent : "";
    if (submit) {
      submit.disabled = true;
      submit.setAttribute("aria-busy", "true");
      submit.textContent = "Transmission…";
    }
    try {
      if (!validateLead(form, true)) return;
      var result = await submitLead(payloadFrom(form));
      if (result && result.ok === false) {
        throw new Error("refus");
      }
      showLeadSuccess(form, result || { reference: makeReference() });
      succeeded = true;
    } catch (error) {
      var status = form.querySelector(".form-status");
      if (status) {
        status.hidden = false;
        status.innerHTML = "";
        var box = document.createElement("div");
        box.className = "form-status__box";
        box.innerHTML = "<h3>La demande n'a pas pu être enregistrée.</h3><p>Rechargez la page ou réessayez plus tard.</p>";
        status.appendChild(box);
      }
    } finally {
      form.dataset.busy = "false";
      if (submit && !succeeded) {
        submit.disabled = false;
        submit.removeAttribute("aria-busy");
        submit.textContent = label;
      }
    }
  }

  $$("form.lead-form").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      handleLeadSubmit(form);
    });
    form.addEventListener("input", function (event) {
      if (event.target.matches("input, select")) clearFieldError(event.target);
      var consent = form.elements.consent;
      if (consent) {
        var wrap = consent.closest(".consent");
        if (wrap) wrap.classList.remove("is-invalid");
      }
    });
  });

  /* ---------------------------------------------------------------------
     Diagnostic progressif
     --------------------------------------------------------------------- */
  var diag = $(".diagnostic");
  if (diag) {
    var form = $("#diagnostic-form");
    var panels = $$("[data-step-panel]", form);
    var steps = $$(".steps li", diag);
    var bar = $(".progress__bar", diag);
    var nextBtn = $("[data-next]", form);
    var backBtn = $("[data-back]", form);
    var success = $("#diagnostic-success");
    var state = { step: 1 };

    function setProgress(step) {
      var percent = (step / panels.length) * 100;
      if (bar) bar.style.width = percent + "%";
      steps.forEach(function (li, index) {
        var n = index + 1;
        li.classList.toggle("is-active", n === step);
        li.classList.toggle("is-done", n < step);
        if (n === step) li.setAttribute("aria-current", "step");
        else li.removeAttribute("aria-current");
      });
      var progress = $(".progress", diag);
      if (progress) progress.setAttribute("aria-valuenow", String(step));
    }

    function validateStep(step) {
      var messages = [];
      if (step === 1) {
        var activity = form.elements.activite;
        if (!activity || activity.value.trim().length < 3) {
          setFieldError(activity, "Décrivez l'activité (3 caractères minimum).");
          messages.push("L'activité est incomplète.");
        } else if (activity) clearFieldError(activity);
      }
      if (step === 2) {
        var effectif = form.elements.effectif;
        var statut = form.elements.statut;
        if (effectif && !effectif.value) {
          setFieldError(effectif, "Choisissez une tranche d'effectif.");
          messages.push("L'effectif n'est pas renseigné.");
        } else if (effectif) clearFieldError(effectif);
        if (statut && !statut.value) {
          setFieldError(statut, "Choisissez une situation.");
          messages.push("Le statut n'est pas renseigné.");
        } else if (statut) clearFieldError(statut);
      }
      if (step === 3) {
        var needs = $$("input[name='need']:checked", form);
        if (!needs.length) {
          messages.push("Sélectionnez au moins un besoin principal.");
          var group = $(".checkgroup--needs", form);
          if (group) group.classList.add("is-invalid");
        } else {
          var groupOk = $(".checkgroup--needs", form);
          if (groupOk) groupOk.classList.remove("is-invalid");
        }
      }
      if (step === 4) {
        var name = form.elements.nom;
        var email = form.elements.email;
        var consent = form.elements.consent;
        if (name && name.value.trim().length < 2) {
          setFieldError(name, "Indiquez votre nom.");
          messages.push("Le nom est incomplet.");
        } else if (name) clearFieldError(name);
        if (email && !EMAIL.test(email.value.trim())) {
          setFieldError(email, "Saisissez une adresse e-mail valide.");
          messages.push("L'e-mail est invalide.");
        } else if (email) clearFieldError(email);
        var phone = form.elements.telephone;
        if (phone && phone.value.trim() && !/^[0-9+() .\-]{7,}$/.test(phone.value.trim())) {
          setFieldError(phone, "Saisissez un numéro de téléphone valide.");
          messages.push("Le téléphone est invalide.");
        } else if (phone) clearFieldError(phone);
        if (consent && !consent.checked) {
          var wrap = consent.closest(".consent");
          if (wrap) wrap.classList.add("is-invalid");
          messages.push("Le consentement est requis.");
        } else if (consent) {
          var consentOk = consent.closest(".consent");
          if (consentOk) consentOk.classList.remove("is-invalid");
        }
      }
      if (messages.length) {
        showErrorSummary(form, messages);
        var first = form.querySelector(".field.is-invalid input, .field.is-invalid select, .consent.is-invalid input");
        if (first) first.focus();
        return false;
      }
      clearErrors(form);
      return true;
    }

    function goTo(step, moveFocus) {
      state.step = step;
      panels.forEach(function (panel) {
        panel.hidden = Number(panel.dataset.stepPanel) !== step;
      });
      setProgress(step);
      var active = form.querySelector('[data-step-panel="' + step + '"] h3');
      if (active && moveFocus) {
        active.setAttribute("tabindex", "-1");
        active.focus({ preventScroll: false });
      }
      if (backBtn) backBtn.hidden = step === 1;
      if (nextBtn) {
        nextBtn.textContent = step === panels.length ? (nextBtn.dataset.finalLabel || "Transmettre ma demande") : "Continuer";
      }
    }

    form.addEventListener("input", function (event) {
      if (event.target.matches("input, select")) clearFieldError(event.target);
      if (event.target.name === "need" && $("input[name='need']:checked", form)) {
        var group = $(".checkgroup--needs", form);
        if (group) group.classList.remove("is-invalid");
      }
      if (event.target.name === "consent") {
        var consentGroup = event.target.closest(".consent");
        if (consentGroup) consentGroup.classList.remove("is-invalid");
      }
      var summary = $(".form-error", form);
      if (summary) summary.hidden = true;
    });

    nextBtn && nextBtn.addEventListener("click", function () {
      if (!validateStep(state.step)) return;
      if (state.step < panels.length) {
        goTo(state.step + 1, true);
      } else {
        form.requestSubmit();
      }
    });
    backBtn && backBtn.addEventListener("click", function () {
      if (state.step > 1) goTo(state.step - 1, true);
    });

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      if (state.step < panels.length) {
        goTo(state.step + 1, true);
        return;
      }
      if (!validateStep(4)) return;
      if (form.dataset.busy === "true") return;
      form.dataset.busy = "true";
      var submit = form.querySelector(".btn--submit");
      if (submit) {
        submit.disabled = true;
        submit.setAttribute("aria-busy", "true");
        submit.textContent = "Transmission…";
      }
      var payload = payloadFrom(form);
      payload.journey = "diagnostic";
      submitLead(payload).then(function (result) {
        if (success) {
          success.hidden = false;
          var summary = $("#diagnostic-summary", success);
          if (summary) {
            summary.innerHTML = "";
            var rows = [
              ["Activité", payload.activite || "—"],
              ["Effectif", payload.effectif || "—"],
              ["Statut", payload.statut || "—"],
              ["Besoin principal", payload.needs.length ? payload.needs.join(", ") : "—"],
              ["Local concerné", payload.localType || "—"],
              ["Coordonnées", payload.email || "—"],
            ];
            rows.forEach(function (row) {
              var div = document.createElement("div");
              var dt = document.createElement("dt");
              var dd = document.createElement("dd");
              dt.textContent = row[0];
              dd.textContent = row[1];
              div.appendChild(dt);
              div.appendChild(dd);
              summary.appendChild(div);
            });
          }
          var ref = $("#diagnostic-reference", success);
          if (ref) ref.textContent = "Référence de démonstration : " + (result.reference || "—");
          form.hidden = true;
          success.scrollIntoView({ block: "nearest", behavior: reduceMotion ? "auto" : "smooth" });
        }
      }).catch(function () {
        if (submit) {
          submit.disabled = false;
          submit.removeAttribute("aria-busy");
          submit.textContent = submit.dataset.finalLabel || "Transmettre ma demande";
        }
        form.dataset.busy = "false";
      });
    });

    goTo(1);
  }

  /* ---------------------------------------------------------------------
     Comparateur qui se remplit au scroll (accueil uniquement)
     --------------------------------------------------------------------- */
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fillPanel = $(".fill__panel");
  if (fillPanel && PAGE === "accueil") {
    var rows = $$(".fill__row", fillPanel);
    var steps = $$(".fill__step", $(".fill__grid"));
    function fillAll() {
      rows.forEach(function (row) { row.classList.add("is-filled"); });
      fillPanel.classList.add("is-complete");
    }
    if (reduceMotion || !("IntersectionObserver" in window)) {
      fillAll();
    } else {
      var observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          var row = fillPanel.querySelector('[data-row="' + entry.target.dataset.fill + '"]');
          if (row) row.classList.add("is-filled");
          observer.unobserve(entry.target);
        });
      }, { threshold: 0.45, rootMargin: "0px 0px -10% 0px" });
      steps.forEach(function (step) {
        if (step.dataset.fill) observer.observe(step);
      });
      rows.forEach(function (row, index) {
        row.addEventListener("transitionend", function () {
          if (rows.every(function (r) { return r.classList.contains("is-filled"); })) {
            fillPanel.classList.add("is-complete");
          }
        });
      });
    }
  }

  /* ---------------------------------------------------------------------
     Petites commodités
     --------------------------------------------------------------------- */
  $$("a[href^='#']").forEach(function (link) {
    link.addEventListener("click", function (event) {
      var id = link.getAttribute("href").slice(1);
      if (!id) return;
      var target = document.getElementById(id);
      if (!target) return;
      event.preventDefault();
      target.scrollIntoView({ block: "start", behavior: reduceMotion ? "auto" : "smooth" });
      if (target.getAttribute("tabindex") === null) {
        target.setAttribute("tabindex", "-1");
        target.focus({ preventScroll: true });
      }
    });
  });
})();
