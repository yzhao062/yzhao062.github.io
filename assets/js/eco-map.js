/* Homepage ecosystem joins (index.html, .eco-frame).
   Above 880px of content width, each kind gets one stroke: from its circle in the packing to the
   top rule of its text, then along that rule, fading outwards. Side kinds join at 45 degrees (the
   45-degree line from the rule's inner end towards the circle, cut where it meets the circle, or,
   when it misses, run to the circle's centre height and then level into the circle); Software and
   Media drop vertically onto their rules. Corners get a 6px fillet. Hovering a circle or its text
   lights the circle, the stroke, and the text together. */
(function () {
  var box = document.querySelector('.eco-frame');
  if (!box) return;
  var cq = box.closest('.eco-cq') || box, ov = box.querySelector('.eco-links'), F = 6, WIDE = 880;

  function n(v) { return v.toFixed(1); }

  function draw() {
    // the same test as the CSS container query on .eco-cq, on the unrounded width
    if (cq.getBoundingClientRect().width < WIDE) {
      ov.innerHTML = ''; ov.setAttribute('width', 0); ov.setAttribute('height', 0); box.classList.remove('eco-live'); return;
    }
    var B = box.getBoundingClientRect(), defs = '', s = '';
    ov.setAttribute('width', B.width);
    ov.setAttribute('height', B.height);
    box.querySelectorAll('.eco-note[data-k]').forEach(function (a) {
      var k = a.dataset.k, disc = box.querySelector('circle[data-c="' + k + '"]');
      if (!disc) return;
      var C = disc.getBoundingClientRect(), A = a.getBoundingClientRect();
      var cx = C.left + C.width / 2 - B.left, cy = C.top + C.height / 2 - B.top, r = C.width / 2;
      var sd = a.dataset.side, left = sd === 'l' || sd === 'bl', o = left ? -1 : 1, ty = Math.round(A.top - B.top) + 0.5;
      var ix = (left ? A.right : A.left) - B.left, ex = (left ? A.left : A.right) - B.left, d, px, py, extra = '';
      if (sd.charAt(0) === 'b') {
        px = cx; py = cy + r;
        d = 'M' + n(px) + ' ' + n(py) + 'L' + n(cx) + ' ' + n(ty - F) + 'Q' + n(cx) + ' ' + ty + ' ' + n(cx + o * F) + ' ' + ty
          + 'L' + n(ex) + ' ' + ty + 'M' + n(ix) + ' ' + ty + 'L' + n(cx) + ' ' + ty;
        extra = '<circle data-l="' + k + '" class="eco-node" cx="' + n(cx) + '" cy="' + ty + '" r="2.2"/>';
      } else {
        var dx = -o / Math.SQRT2, dy = (cy > ty ? 1 : -1) / Math.SQRT2;
        var wx = ix - cx, wy = ty - cy, bb = wx * dx + wy * dy, cc = wx * wx + wy * wy - r * r, disc2 = bb * bb - cc;
        var kx = ix + dx * F, ky = ty + dy * F;
        if (disc2 >= 0) {
          var t = -bb - Math.sqrt(disc2);
          px = ix + dx * t; py = ty + dy * t;
          d = 'M' + n(px) + ' ' + n(py) + 'L' + n(kx) + ' ' + n(ky);
        } else {
          var qx = ix + dx * Math.SQRT2 * Math.abs(cy - ty);
          px = cx + o * r; py = cy;
          d = 'M' + n(px) + ' ' + n(py) + 'L' + n(qx - o * F) + ' ' + n(cy) + 'Q' + n(qx) + ' ' + n(cy) + ' ' + n(qx - dx * F) + ' ' + n(cy - dy * F)
            + 'L' + n(kx) + ' ' + n(ky);
        }
        d += 'Q' + n(ix) + ' ' + ty + ' ' + n(ix + o * F) + ' ' + ty + 'L' + n(ex) + ' ' + ty;
      }
      var id = 'eco-grad-' + k;
      defs += '<linearGradient id="' + id + '" gradientUnits="userSpaceOnUse" x1="' + n(ix) + '" y1="0" x2="' + n(ex) + '" y2="0">'
        + '<stop offset="0" stop-color="#990000" stop-opacity=".7"/><stop offset=".55" stop-color="#990000" stop-opacity=".32"/>'
        + '<stop offset="1" stop-color="#990000" stop-opacity=".08"/></linearGradient>';
      s += '<path data-l="' + k + '" stroke="url(#' + id + ')" d="' + d + '"/>' + extra
        + '<circle data-l="' + k + '" class="eco-dot" cx="' + n(px) + '" cy="' + n(py) + '" r="2.8"/>';
    });
    ov.innerHTML = '<defs>' + defs + '</defs>' + s;
    box.classList.add('eco-live');
  }

  function light(k, on) {
    box.querySelectorAll('[data-l="' + k + '"], .eco-note[data-k="' + k + '"], .eco-kc[data-g="' + k + '"]').forEach(function (e) {
      e.classList.toggle('is-hot', on);
    });
  }
  box.querySelectorAll('.eco-note[data-k], .eco-kc[data-g]').forEach(function (e) {
    var k = e.dataset.k || e.dataset.g;
    e.addEventListener('mouseenter', function () { light(k, true); });
    e.addEventListener('mouseleave', function () { light(k, false); });
  });

  // Back and Forward restore the page with the clicked kind still lit; clear it.
  // (The circle links draw no focus outline: a ring inside the scaled SVG would cover the figure.)
  window.addEventListener('pageshow', function () {
    box.querySelectorAll('.is-hot').forEach(function (e) { e.classList.remove('is-hot'); });
  });

  if ('ResizeObserver' in window) new ResizeObserver(draw).observe(box);
  else window.addEventListener('resize', draw);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw);
  window.addEventListener('load', draw);
  draw();
})();
