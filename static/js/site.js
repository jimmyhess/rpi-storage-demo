(function () {
  var toggle = document.querySelector("[data-nav-toggle]");
  var nav = document.querySelector("[data-nav]");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.textContent = open ? "Close" : "Menu";
    });
  }

  document.querySelectorAll("[data-lot]").forEach(function (lot) {
    var panel = lot.querySelector("[data-panel]");
    var title = lot.querySelector("[data-panel-title]");
    var copy = lot.querySelector("[data-panel-copy]");
    var price = lot.querySelector("[data-panel-price]");
    var go = lot.querySelector("[data-panel-go]");
    var doors = lot.querySelectorAll(".door");
    var chips = lot.querySelectorAll("[data-size-chip]");

    function select(door) {
      doors.forEach(function (d) { d.classList.remove("is-selected"); });
      door.classList.add("is-selected");
      var status = door.getAttribute("data-status");
      var id = door.getAttribute("data-unit");
      var label = door.getAttribute("data-label");
      var amount = door.getAttribute("data-price");
      var fits = door.getAttribute("data-fits");
      var place = door.getAttribute("data-place");
      title.textContent = "Unit " + id;
      if (status === "open") {
        copy.textContent = label + " at " + place + ". " + fits;
        price.hidden = false;
        price.innerHTML = "$" + amount + " <span>a month</span>";
        go.hidden = false;
        go.href = door.getAttribute("href") || go.href;
        go.textContent = "Reserve this unit";
        go.removeAttribute("aria-disabled");
      } else if (status === "hold") {
        copy.textContent = label + " is on hold in this example. Pick a gold door to reserve one.";
        price.hidden = true;
        go.hidden = true;
      } else {
        copy.textContent = label + " is rented in this example. Gold doors are the open ones.";
        price.hidden = true;
        go.hidden = true;
      }
    }

    doors.forEach(function (door) {
      door.addEventListener("click", function (event) {
        if (door.tagName === "A") event.preventDefault();
        select(door);
      });
    });

    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        var size = chip.getAttribute("data-size-chip");
        chips.forEach(function (c) { c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
        lot.querySelectorAll(".brow").forEach(function (row) {
          row.hidden = size !== "all" && row.getAttribute("data-size") !== size;
        });
      });
    });

    var params = new URLSearchParams(window.location.search);
    var wanted = params.get("unit");
    var size = params.get("size");
    if (size) {
      chips.forEach(function (chip) {
        if (chip.getAttribute("data-size-chip") === size) chip.click();
      });
    }
    if (wanted) {
      doors.forEach(function (door) {
        if (door.getAttribute("data-unit") === wanted) select(door);
      });
    }
  });

  document.querySelectorAll("[data-unit-browser]").forEach(function (browser) {
    var chips = browser.querySelectorAll("[data-filter]");
    var cards = browser.querySelectorAll("[data-card]");
    var groups = browser.querySelectorAll("[data-group]");
    var empty = browser.querySelector("[data-empty]");

    function apply() {
      var size = "all";
      var facility = "all";
      chips.forEach(function (chip) {
        if (chip.getAttribute("aria-pressed") === "true") {
          if (chip.getAttribute("data-filter") === "size") size = chip.getAttribute("data-value");
          if (chip.getAttribute("data-filter") === "facility") facility = chip.getAttribute("data-value");
        }
      });
      var shown = 0;
      cards.forEach(function (card) {
        var okSize = size === "all" || card.getAttribute("data-size") === size;
        var okFac = facility === "all" || card.getAttribute("data-facility") === facility;
        var ok = okSize && okFac;
        card.hidden = !ok;
        if (ok) shown += 1;
      });
      groups.forEach(function (group) {
        var any = group.querySelector("[data-card]:not([hidden])");
        group.hidden = !any;
      });
      if (empty) empty.hidden = shown !== 0;
      var url = new URL(window.location.href);
      if (size === "all") url.searchParams.delete("size"); else url.searchParams.set("size", size);
      if (facility === "all") url.searchParams.delete("facility"); else url.searchParams.set("facility", facility);
      history.replaceState(null, "", url.pathname + url.search);
    }

    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        var kind = chip.getAttribute("data-filter");
        chips.forEach(function (other) {
          if (other.getAttribute("data-filter") === kind) {
            other.setAttribute("aria-pressed", other === chip ? "true" : "false");
          }
        });
        apply();
      });
    });

    var params = new URLSearchParams(window.location.search);
    ["size", "facility"].forEach(function (kind) {
      var value = params.get(kind);
      if (!value) return;
      chips.forEach(function (chip) {
        if (chip.getAttribute("data-filter") === kind && chip.getAttribute("data-value") === value) {
          chip.click();
        }
      });
    });
  });

  var form = document.querySelector("[data-reserve-form]");
  if (!form) return;
  var dataNode = document.getElementById("rpi-openings");
  var openings = [];
  if (dataNode) {
    var parsed = JSON.parse(dataNode.textContent);
    openings = typeof parsed === "string" ? JSON.parse(parsed) : parsed;
  }
  var params = new URLSearchParams(window.location.search);
  var facility = params.get("facility");
  var unit = params.get("unit");
  var chooser = document.querySelector("[data-chooser]");
  var sheet = document.querySelector("[data-sheet]");
  var match = openings.find(function (item) {
    return item.facility === facility && item.unit === unit;
  });

  function codeFor(item) {
    var s = item.facility + item.unit;
    var n = 0;
    for (var i = 0; i < s.length; i++) n = (n * 33 + s.charCodeAt(i)) >>> 0;
    return "RPI-" + String((n % 9000) + 1000);
  }

  if (facility && chooser && !match) {
    chooser.querySelectorAll("[data-fac-block]").forEach(function (block) {
      block.hidden = block.getAttribute("data-fac-block") !== facility;
    });
  }

  if (match && sheet) {
    if (chooser) chooser.hidden = true;
    sheet.hidden = false;
    document.querySelector("[data-sheet-title]").textContent = "Unit " + match.unit + " at " + match.facilityName;
    document.querySelector("[data-sheet-copy]").textContent = match.label + " · " + match.sqft + " sq ft · " + match.street + ", " + match.city;
    document.querySelector("[data-sheet-price]").innerHTML = "$" + match.price + " <span>a month</span>";
    document.querySelector("[data-sheet-fits]").textContent = match.fits;
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    if (!match) return;
    var name = form.querySelector("[name=name]");
    var phone = form.querySelector("[name=phone]");
    var email = form.querySelector("[name=email]");
    var day = form.querySelector("[name=move]");
    var fields = [name, phone, email, day];
    var ok = true;
    fields.forEach(function (field) {
      var note = field.parentElement.querySelector(".form-error");
      if (note) note.remove();
      if (!field.value.trim()) {
        ok = false;
        var p = document.createElement("p");
        p.className = "form-error";
        p.textContent = "This one is needed.";
        field.insertAdjacentElement("afterend", p);
      }
    });
    if (!ok) return;
    form.hidden = true;
    var done = document.querySelector("[data-confirm]");
    done.hidden = false;
    document.querySelector("[data-confirm-code]").textContent = codeFor(match);
    document.querySelector("[data-confirm-copy]").textContent =
      name.value.trim() + ", unit " + match.unit + " at " + match.facilityName +
      " (" + match.label + ", $" + match.price + " a month). Move-in " + day.value + ".";
    done.focus();
  });
})();
