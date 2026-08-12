/* ===================================================================
   ELAIA — SCRIPTS
   -------------------------------------------------------------------
   1. Progressive-enhancement flag
   2. Mobile navigation
   3. Sticky header state
   4. Scroll reveal
   5. Gallery lightbox
   6. Reservation form validation
   7. Footer year
   -------------------------------------------------------------------
   One file for the whole site. Every block checks that its elements
   exist first, so the same script can run on all six pages without
   throwing on the pages that lack a gallery or a form.
=================================================================== */

(function () {
  "use strict";

  /* =================================================================
     1. PROGRESSIVE-ENHANCEMENT FLAG
     Adding .js to <html> is what lets the CSS hide reveal elements.
     If this script never runs, nothing is hidden and the site still
     reads perfectly — content must never depend on JS to be visible.
  ================================================================= */
  var root = document.documentElement;
  root.classList.add("js");

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;


  /* =================================================================
     2. MOBILE NAVIGATION
  ================================================================= */
  (function nav() {
    var toggle = document.getElementById("navToggle");
    var panel = document.getElementById("navMenu");
    if (!toggle || !panel) return;

    function setOpen(open) {
      panel.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    }

    toggle.addEventListener("click", function () {
      setOpen(!panel.classList.contains("is-open"));
    });

    // Close after choosing a destination
    panel.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { setOpen(false); });
    });

    // Escape closes and returns focus to the toggle, so keyboard users
    // are not stranded inside a closed menu.
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && panel.classList.contains("is-open")) {
        setOpen(false);
        toggle.focus();
      }
    });

    // Clicking outside closes it
    document.addEventListener("click", function (e) {
      if (!panel.classList.contains("is-open")) return;
      if (panel.contains(e.target) || toggle.contains(e.target)) return;
      setOpen(false);
    });

    // If the viewport grows past the desktop breakpoint while the panel
    // is open, reset it — otherwise max-height fights the desktop layout.
    var desktop = window.matchMedia("(min-width: 940px)");
    var onChange = function (e) { if (e.matches) setOpen(false); };
    if (desktop.addEventListener) desktop.addEventListener("change", onChange);
    else desktop.addListener(onChange); // older Safari
  })();


  /* =================================================================
     3. STICKY HEADER STATE
     Border + shadow appear only after scrolling, so the header sits
     flush against the hero photograph at the top of the page.
  ================================================================= */
  (function stickyHeader() {
    var header = document.getElementById("siteHeader");
    if (!header) return;

    var ticking = false;
    function update() {
      header.classList.toggle("is-stuck", window.scrollY > 10);
      ticking = false;
    }

    // Scroll fires far more often than the screen repaints, so the work
    // is deferred to the next frame. `passive` tells the browser we will
    // never preventDefault, which keeps scrolling smooth.
    window.addEventListener("scroll", function () {
      if (!ticking) {
        window.requestAnimationFrame(update);
        ticking = true;
      }
    }, { passive: true });

    update();
  })();


  /* =================================================================
     4. SCROLL REVEAL
     IntersectionObserver lets the browser tell us when an element
     enters view — no scroll handler measuring positions every frame.
     Each element is unobserved once shown, so the work stops.
  ================================================================= */
  (function reveal() {
    var els = document.querySelectorAll(".reveal");
    if (!els.length) return;

    if (reduceMotion || !("IntersectionObserver" in window)) {
      els.forEach(function (el) { el.classList.add("is-visible"); });
      return;
    }

    var io = new IntersectionObserver(function (entries, obs) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        obs.unobserve(entry.target);
      });
    }, { threshold: 0.1, rootMargin: "0px 0px -50px 0px" });

    els.forEach(function (el) { io.observe(el); });
  })();


  /* =================================================================
     5. GALLERY LIGHTBOX
     Kept deliberately small: open, close, arrow through, restore focus.
     No library, no swipe gestures, no captions — the brief asked for a
     gallery, not a photo-management app.
  ================================================================= */
  (function lightbox() {
    var box = document.getElementById("lightbox");
    var img = document.getElementById("lightboxImg");
    var closeBtn = document.getElementById("lightboxClose");
    if (!box || !img || !closeBtn) return;

    var triggers = Array.prototype.slice.call(
      document.querySelectorAll(".gitem__btn"));
    if (!triggers.length) return;

    var lastFocused = null;
    var index = -1;

    function show(i) {
      index = (i + triggers.length) % triggers.length;
      var btn = triggers[index];
      var thumb = btn.querySelector("img");
      img.src = btn.dataset.full;
      // Reuse the thumbnail's alt so the enlarged view is described too.
      img.alt = thumb ? thumb.alt : "";
    }

    function open(i) {
      lastFocused = document.activeElement;
      show(i);
      box.hidden = false;
      document.body.style.overflow = "hidden";  // stop the page scrolling behind
      closeBtn.focus();
    }

    function close() {
      box.hidden = true;
      img.src = "";
      document.body.style.overflow = "";
      if (lastFocused) lastFocused.focus();   // return focus where it started
    }

    triggers.forEach(function (btn, i) {
      btn.addEventListener("click", function () { open(i); });
    });

    closeBtn.addEventListener("click", close);

    // Clicking the backdrop (but not the photo) closes
    box.addEventListener("click", function (e) {
      if (e.target === box) close();
    });

    document.addEventListener("keydown", function (e) {
      if (box.hidden) return;
      if (e.key === "Escape") { close(); return; }
      if (e.key === "ArrowRight") { show(index + 1); return; }
      if (e.key === "ArrowLeft") { show(index - 1); return; }
      // Simple focus trap: the dialog has exactly one focusable control,
      // so Tab is held on the close button rather than escaping to the
      // page behind the overlay.
      if (e.key === "Tab") { e.preventDefault(); closeBtn.focus(); }
    });
  })();


  /* =================================================================
     6. RESERVATION FORM VALIDATION

     The form carries novalidate so the messaging can be styled and
     timed sensibly, but every field keeps its native `required` and
     correct `type`. That keeps the markup meaningful to assistive tech
     and means the browser still helps if this script fails.

     Timing: validate on blur, then live-correct only AFTER a field has
     already errored. Validating every keystroke from the start tells
     someone their email is invalid while they are still typing it.
  ================================================================= */
  (function reservationForm() {
    var form = document.getElementById("resForm");
    if (!form) return;

    var status = document.getElementById("formStatus");

    function byId(id) { return document.getElementById(id); }

    var fields = [
      {
        el: byId("name"), err: byId("nameErr"),
        check: function (v) {
          return v.trim().length >= 2 ? "" : "Please enter your name.";
        }
      },
      {
        el: byId("phone"), err: byId("phoneErr"),
        check: function (v) {
          var digits = v.replace(/[^\d]/g, "");
          return digits.length >= 8
            ? "" : "Please enter a phone number we can reach you on.";
        }
      },
      {
        el: byId("email"), err: byId("emailErr"),
        // Deliberately loose. Over-strict email patterns reject valid
        // addresses; this catches typos without gatekeeping real people.
        check: function (v) {
          return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim())
            ? "" : "Please enter a valid email address.";
        }
      },
      {
        el: byId("date"), err: byId("dateErr"),
        check: function (v) {
          if (!v) return "Please choose a date.";
          var picked = new Date(v + "T00:00:00");
          var today = new Date();
          today.setHours(0, 0, 0, 0);
          if (picked < today) return "Please choose today or a later date.";
          // Monday === 1. The restaurant is closed; say so here rather
          // than letting someone submit a booking that cannot exist.
          if (picked.getDay() === 1) return "We are closed on Mondays.";
          return "";
        }
      },
      {
        el: byId("time"), err: byId("timeErr"),
        check: function (v) { return v ? "" : "Please choose a time."; }
      },
      {
        el: byId("guests"), err: byId("guestsErr"),
        check: function (v) { return v ? "" : "Please choose party size."; }
      }
    ].filter(function (f) { return f.el && f.err; });

    function setError(f, msg) {
      var wrap = f.el.closest(".field");
      if (wrap) wrap.classList.toggle("has-error", Boolean(msg));
      f.el.setAttribute("aria-invalid", msg ? "true" : "false");
      f.err.textContent = msg;
    }

    fields.forEach(function (f) {
      f.el.addEventListener("blur", function () {
        setError(f, f.check(f.el.value));
      });
      var live = function () {
        var wrap = f.el.closest(".field");
        if (wrap && wrap.classList.contains("has-error")) {
          setError(f, f.check(f.el.value));
        }
      };
      f.el.addEventListener("input", live);
      f.el.addEventListener("change", live);
    });

    // Stop anyone picking a past date in the native picker
    var dateEl = byId("date");
    if (dateEl && !dateEl.min) {
      var t = new Date();
      dateEl.min = t.getFullYear() + "-" +
        String(t.getMonth() + 1).padStart(2, "0") + "-" +
        String(t.getDate()).padStart(2, "0");
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();

      var firstBad = null;
      fields.forEach(function (f) {
        var msg = f.check(f.el.value);
        setError(f, msg);
        if (msg && !firstBad) firstBad = f.el;
      });

      if (firstBad) {
        firstBad.focus();
        status.className = "form__status is-err";
        status.textContent = "Please check the highlighted fields above.";
        return;
      }

      /* -------------------------------------------------------------
         PROTOTYPE ONLY — NOTHING IS SENT.

         There is no backend, so this must not claim the reservation is
         booked. The wording below says "request received by this form"
         and tells the guest to phone for same-day bookings.

         To make it real, replace this whole block with either:
           a) a fetch() POST to a form service (Formspree / Basin), or
           b) native submission — add action + method to the <form> and
              delete this preventDefault handler entirely, or
           c) a call to your own endpoint that talks to a booking
              provider's API (the API key must live server-side).
      ------------------------------------------------------------- */
      console.warn(
        "[Elaia] Demo form — no backend is connected, so nothing was sent. " +
        "See js/script.js section 6 for where to wire this up."
      );

      status.className = "form__status is-ok";
      status.textContent =
        "Thank you — your request has been filled in correctly. " +
        "This demo site has no booking system connected yet, so nothing " +
        "has been sent. Please call +357 25 761 480 to confirm a table.";

      form.reset();
      fields.forEach(function (f) { setError(f, ""); });
    });
  })();


  /* =================================================================
     7. FOOTER YEAR
  ================================================================= */
  (function year() {
    var el = document.getElementById("year");
    if (el) el.textContent = new Date().getFullYear();
  })();

})();
