(function () {
  "use strict";

  /* ---------- Glass navigation scroll state ---------- */
  var proNav = document.querySelector(".pro-nav");
  if (proNav) {
    var ticking = false;
    function onScroll() {
      if (!ticking) {
        window.requestAnimationFrame(function () {
          proNav.classList.toggle("scrolled", window.scrollY > 24);
          ticking = false;
        });
        ticking = true;
      }
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Chat with EMMA ---------- */
  var log = document.getElementById("chatLog");
  var form = document.getElementById("chatForm");
  var input = document.getElementById("chatInput");
  if (!log || !form || !input) return;

  function addMsg(text, who) {
    var div = document.createElement("div");
    div.className = "msg " + who;
    div.textContent = text;
    log.appendChild(div);
    log.scrollTop = log.scrollHeight;
    return div;
  }

  function addTyping() {
    var div = document.createElement("div");
    div.className = "msg bot typing";
    div.innerHTML = "<span></span><span></span><span></span>";
    log.appendChild(div);
    log.scrollTop = log.scrollHeight;
    return div;
  }

  var who = window.PRO_NAME && window.PRO_NAME !== "there" ? window.PRO_NAME : "friend";
  addMsg(
    "Hey " + who + " — I'm EMMA, your 3D career mentor. Ask me about careers, exams like JEE/NEET/UPSC, scholarships, colleges or study plans.",
    "bot"
  );

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var text = input.value.trim();
    if (!text) return;
    input.value = "";
    addMsg(text, "user");

    var typing = addTyping();
    var btn = form.querySelector("button[type='submit']");
    input.disabled = true;
    if (btn) btn.disabled = true;

    fetch(form.action, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-Requested-With": "fetch"
      },
      body: JSON.stringify({ message: text })
    }).then(function (res) {
      return res.json();
    }).then(function (data) {
      typing.remove();
      addMsg(data.reply || "I didn't quite get that. Try again?", "bot");
    }).catch(function () {
      typing.remove();
      addMsg("I hit a snag — give me a moment and try again.", "bot");
    }).finally(function () {
      input.disabled = false;
      if (btn) btn.disabled = false;
      input.focus();
    });
  });

  input.focus();
})();
