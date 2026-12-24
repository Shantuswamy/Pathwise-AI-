(function () {
  "use strict";

  var root = document.documentElement;
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduced) root.classList.add("no-anim");

  /* ---------- Floating nav blur on scroll ---------- */
  var navbar = document.getElementById("navbar");
  if (navbar) {
    var ticking = false;
    function onScroll() {
      if (!ticking) {
        window.requestAnimationFrame(function () {
          navbar.classList.toggle("scrolled", window.scrollY > 24);
          ticking = false;
        });
        ticking = true;
      }
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Reveal motion ---------- */
  var revealEls = document.querySelectorAll(".reveal");
  function showAll() {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  }

  if (!reduced && window.gsap) {
    gsap.registerPlugin(ScrollTrigger);

    // Hero intro
    if (document.querySelector(".hero-fade")) {
      gsap.fromTo(".hero-fade",
        { opacity: 0, y: 40 },
        { opacity: 1, y: 0, duration: 1.5, ease: "power3.out", stagger: 0.15, delay: 0.2 }
      );
    }

    // Scroll reveals
    revealEls.forEach(function (el) {
      gsap.fromTo(el,
        { opacity: 0, y: 44 },
        {
          opacity: 1, y: 0, duration: 1.4, ease: "power3.out",
          scrollTrigger: { trigger: el, start: "top 88%", toggleActions: "play none none none" }
        }
      );
    });
  } else if (!reduced && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    showAll();
  }

  /* ---------- Password show/hide ---------- */
  document.querySelectorAll(".toggle-eye").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var input = document.getElementById(btn.getAttribute("data-toggle"));
      if (!input) return;
      var show = input.type === "password";
      input.type = show ? "text" : "password";
      btn.setAttribute("aria-label", show ? "Hide password" : "Show password");
      var eyePath = btn.querySelector(".icon-eye path");
      if (eyePath) {
        eyePath.setAttribute("d", show
          ? "M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24M1 1l22 22"
          : "M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z");
      }
      var eyeCircle = btn.querySelector(".icon-eye circle");
      if (eyeCircle) {
        eyeCircle.setAttribute("cx", show ? "-1" : "12");
        eyeCircle.setAttribute("cy", show ? "-1" : "12");
        eyeCircle.setAttribute("r", show ? "0" : "3");
      }
    });
  });

  /* ---------- Generating overlay (on analysis forms) ---------- */
  var overlay = document.getElementById("loaderOverlay");
  if (overlay) {
    var MIN_ANALYZE_MS = 5000;
    document.querySelectorAll("form[data-analyze]").forEach(function (form) {
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        var btn = form.querySelector("button[type='submit']");
        var started = Date.now();
        overlay.hidden = false;
        if (btn) btn.disabled = true;

        fetch(form.action, {
          method: "POST",
          body: new FormData(form),
          headers: { "X-Requested-With": "fetch" }
        }).then(function (res) {
          if (!res.ok) throw new Error("Analyse failed with status " + res.status);
          return res.json();
        }).then(function (json) {
          var wait = Math.max(0, MIN_ANALYZE_MS - (Date.now() - started));
          window.setTimeout(function () {
            window.location.href = (json && json.redirect) || form.action;
          }, wait);
        }).catch(function () {
          overlay.hidden = true;
          if (btn) btn.disabled = false;
          alert("Something went wrong while analysing. Please try again.");
        });
      });
    });
  }

  /* ---------- Landing page 3D model ---------- */
  var splineLanding = document.getElementById("spline-landing");
  if (splineLanding && window.loadSplineScene) {
    window.loadSplineScene(
      splineLanding,
      "https://prod.spline.design/kZDDjO5HuC9GJUM2/scene.splinecode"
    ).catch(function () {
      splineLanding.parentElement.classList.add("spline-failed");
    });
  }

  /* ---------- Custom cursor (fine pointers only) ---------- */
  if (!reduced && window.matchMedia("(pointer: fine)").matches) {
    var dot = document.querySelector(".cursor-dot");
    var ring = document.querySelector(".cursor-ring");
    if (dot && ring) {
      document.documentElement.classList.add("has-cursor");
      var cx = window.innerWidth / 2, cy = window.innerHeight / 2;
      var rx = cx, ry = cy, seen = false;

      window.addEventListener("pointermove", function (e) {
        cx = e.clientX; cy = e.clientY;
        if (!seen) { seen = true; dot.style.opacity = 1; ring.style.opacity = 1; }
      }, { passive: true });

      document.addEventListener("pointerover", function (e) {
        ring.classList.toggle("hovering",
          !!e.target.closest("a, button, .chip, input, select, textarea, label, summary"));
      });

      window.addEventListener("pointerleave", function () {
        seen = false;
        dot.style.opacity = 0;
        ring.style.opacity = 0;
      });

      (function loop() {
        rx += (cx - rx) * 0.16;
        ry += (cy - ry) * 0.16;
        dot.style.left = cx + "px";
        dot.style.top = cy + "px";
        ring.style.left = rx + "px";
        ring.style.top = ry + "px";
        window.requestAnimationFrame(loop);
      })();
    }
  }

  /* ---------- Tab switching (login / signup) ---------- */
  var tabRoot = document.querySelector("[data-tabs]");
  if (tabRoot) {
    var defaultTab = tabRoot.getAttribute("data-active-tab") || "login";
    var btns = tabRoot.querySelectorAll(".tab-btn");
    var panels = tabRoot.querySelectorAll(".tab-panel");

    var signinHead = tabRoot.querySelector(".signin-head");
    var footLogin = tabRoot.querySelector(".foot-login");
    var footSignup = tabRoot.querySelector(".foot-signup");
    var headData = {
      login: { t: "Welcome back", s: "Sign in to your account to continue" },
      signup: { t: "Create your account", s: "Sign up to start your career journey" }
    };

    function activate(tab) {
      btns.forEach(function (b) {
        b.classList.toggle("active", b.getAttribute("data-tab") === tab);
      });
      panels.forEach(function (p) {
        p.classList.toggle("active", p.id === "tab-" + tab);
      });
      if (signinHead) {
        var d = headData[tab] || headData.login;
        var h1 = signinHead.querySelector("h1");
        var p = signinHead.querySelector("p");
        if (h1) h1.textContent = d.t;
        if (p) p.textContent = d.s;
      }
      if (footLogin) footLogin.style.display = tab === "login" ? "" : "none";
      if (footSignup) footSignup.style.display = tab === "signup" ? "" : "none";
    }

    btns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        activate(btn.getAttribute("data-tab"));
      });
    });
    tabRoot.querySelectorAll("[data-goto]").forEach(function (link) {
      link.addEventListener("click", function (e) {
        e.preventDefault();
        activate(link.getAttribute("data-goto"));
      });
    });
    activate(defaultTab);
  }
})();
