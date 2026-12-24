(function () {
  "use strict";

  var RUNTIME_URL = "https://unpkg.com/@splinetool/runtime/build/runtime.js";
  var runtimePromise = null;

  function getRuntime() {
    if (!runtimePromise) {
      runtimePromise = import(RUNTIME_URL).catch(function (err) {
        runtimePromise = null;
        throw err;
      });
    }
    return runtimePromise;
  }

  window.loadSplineScene = function (canvas, sceneUrl) {
    return getRuntime().then(function (mod) {
      var app = new mod.Application(canvas);
      return app.load(sceneUrl).then(function () { return app; });
    });
  };
})();
