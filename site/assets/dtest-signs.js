/* Road signs drawn as SVG (original drawings, Saudi/Vienna-convention style). DTSIGN(id) → SVG string. */
(function () {
  var R = "#d0021b", B = "#1f5fbf", K = "#111", W = "#fff";
  function svg(inner) { return '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" role="img">' + inner + "</svg>"; }
  function tri(x) { return svg('<path d="M50 6 L95 88 Q96 92 92 92 L8 92 Q4 92 5 88 Z" fill="' + R + '"/><path d="M50 20 L83 83 L17 83 Z" fill="' + W + '"/><g transform="translate(6,12) scale(0.88)">' + x + "</g>"); }
  function ban(x, slash) { return svg('<circle cx="50" cy="50" r="46" fill="' + R + '"/><circle cx="50" cy="50" r="36" fill="' + W + '"/>' + x + (slash ? '<path d="M24 24 L76 76" stroke="' + R + '" stroke-width="8"/>' : "")); }
  function blue(x) { return svg('<circle cx="50" cy="50" r="46" fill="' + B + '"/>' + x); }
  function info(x) { return svg('<rect x="6" y="6" width="88" height="88" rx="10" fill="' + B + '"/>' + x); }
  function arrow(d, col, w) { return '<path d="' + d + '" stroke="' + (col || K) + '" stroke-width="' + (w || 8) + '" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'; }
  function head(x, y, ang, col, s) {
    s = s || 1; return '<path d="M0 -11 L10 6 L-10 6 Z" transform="translate(' + x + " " + y + ") rotate(" + ang + ") scale(" + s + ')" fill="' + (col || K) + '"/>';
  }
  function text(t, size, col, y) { return '<text x="50" y="' + (y || 50) + '" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="' + size + '" fill="' + (col || K) + '" text-anchor="middle" dominant-baseline="central">' + t + "</text>"; }
  function person(x, y, s, col) {
    col = col || K; s = s || 1;
    return '<g transform="translate(' + x + " " + y + ") scale(" + s + ')" fill="' + col + '" stroke="' + col + '" stroke-linecap="round" stroke-width="4.5">' +
      '<circle cx="0" cy="-20" r="5" stroke="none"/><path d="M0 -13 L-2 4 M-2 4 L-9 18 M-2 4 L6 17 M0 -9 L-9 -1 M0 -9 L9 -3" fill="none"/></g>';
  }
  function car(x, y, s, col) {
    col = col || K; s = s || 1;
    return '<g transform="translate(' + x + " " + y + ") scale(" + s + ')"><path d="M-17 4 L-14 -6 Q-12 -10 -8 -10 L8 -10 Q12 -10 14 -6 L17 4 L17 10 L-17 10 Z" fill="' + col + '"/>' +
      '<rect x="-15" y="10" width="7" height="5" rx="2" fill="' + col + '"/><rect x="8" y="10" width="7" height="5" rx="2" fill="' + col + '"/>' +
      '<path d="M-11 -2 L-9 -7 L9 -7 L11 -2 Z" fill="' + W + '"/></g>';
  }
  var S = {
    stop: svg('<path d="M30 4 L70 4 L96 30 L96 70 L70 96 L30 96 L4 70 L4 30 Z" fill="' + R + '"/><path d="M32 9 L68 9 L91 32 L91 68 L68 91 L32 91 L9 68 L9 32 Z" fill="none" stroke="' + W + '" stroke-width="3"/>' + text("قف", 26, W, 38) + text("STOP", 21, W, 65)),
    yield: svg('<path d="M8 10 L92 10 Q96 10 94 14 L52 90 Q50 94 48 90 L6 14 Q4 10 8 10 Z" fill="' + R + '"/><path d="M22 19 L78 19 L50 71 Z" fill="' + W + '"/>'),
    noentry: svg('<circle cx="50" cy="50" r="46" fill="' + R + '"/><rect x="18" y="42" width="64" height="16" fill="' + W + '"/>'),
    noparking: svg('<circle cx="50" cy="50" r="46" fill="' + R + '"/><circle cx="50" cy="50" r="36" fill="' + B + '"/><path d="M25 25 L75 75" stroke="' + R + '" stroke-width="9"/>'),
    nostopping: svg('<circle cx="50" cy="50" r="46" fill="' + R + '"/><circle cx="50" cy="50" r="36" fill="' + B + '"/><path d="M25 25 L75 75 M75 25 L25 75" stroke="' + R + '" stroke-width="9"/>'),
    speed80: ban(text("80", 34)), speed120: ban(text("120", 30)), speed50: ban(text("50", 34)),
    endspeed: svg('<circle cx="50" cy="50" r="46" fill="' + W + '" stroke="#333" stroke-width="3"/>' + text("80", 34, "#555") + '<path d="M22 78 L78 22" stroke="#222" stroke-width="5"/>'),
    noovertake: ban(car(36, 52, 0.85, R) + car(64, 52, 0.85, K)),
    nouturn: ban(arrow("M40 70 L40 42 Q40 30 52 30 Q64 30 64 42 L64 56") + head(64, 62, 180), true),
    noleft: ban(arrow("M58 72 L58 48 Q58 40 50 40 L34 40") + head(30, 40, -90), true),
    noright: ban(arrow("M42 72 L42 48 Q42 40 50 40 L66 40") + head(70, 40, 90), true),
    nopedestrian: ban(person(50, 52, 1), true),
    notrucks: ban('<path d="M24 38 L56 38 L56 62 L24 62 Z M56 46 L68 46 L76 54 L76 62 L56 62 Z" fill="' + K + '"/><circle cx="34" cy="65" r="5" fill="' + K + '"/><circle cx="66" cy="65" r="5" fill="' + K + '"/>', true),
    nohorn: ban('<path d="M30 44 L42 44 L60 32 L60 68 L42 56 L30 56 Z" fill="' + K + '"/><path d="M66 40 Q72 50 66 60" stroke="' + K + '" stroke-width="4" fill="none"/>', true),
    height4: ban(text("4m", 26) + head(50, 24, 180, K, 0.7) + head(50, 76, 0, K, 0.7)),
    ahead: blue(arrow("M50 78 L50 34", W, 10) + head(50, 26, 0, W, 1.3)),
    turnright: blue(arrow("M40 78 L40 50 Q40 40 50 40 L62 40", W, 10) + head(70, 40, 90, W, 1.3)),
    keepright: blue(arrow("M34 34 L62 62", W, 10) + head(67, 67, 135, W, 1.3)),
    roundabout: blue('<g fill="none" stroke="' + W + '" stroke-width="8"><path d="M50 24 A26 26 0 0 1 72 37"/><path d="M73 63 A26 26 0 0 1 50 76" /><path d="M28 63 A26 26 0 0 1 28 37"/></g>' + head(75, 42, 150, W) + head(45, 77, 270, W) + head(30, 31, 30, W)),
    pedonly: blue(person(50, 54, 1.25, W)),
    oneway: info('<rect x="14" y="36" width="56" height="28" fill="' + W + '"/><path d="M68 26 L90 50 L68 74 Z" fill="' + W + '"/>'),
    parking: info(text("P", 62, W, 54)),
    hospital: info('<rect x="26" y="20" width="48" height="60" rx="4" fill="' + W + '"/>' + text("H", 44, B, 51)),
    deadend: info('<rect x="42" y="38" width="16" height="48" fill="' + W + '"/><rect x="26" y="22" width="48" height="16" fill="' + R + '"/>'),
    crossinginfo: info('<path d="M50 14 L88 84 L12 84 Z" fill="' + W + '"/>' + person(50, 60, 0.95) + '<path d="M28 80 L72 80" stroke="' + K + '" stroke-width="3" stroke-dasharray="6 4"/>'),
    curveright: tri(arrow("M44 76 L44 58 Q44 46 56 40") + head(60, 38, 60)),
    doublecurve: tri(arrow("M42 78 L42 66 Q42 58 52 54 Q60 50 58 42") + head(57, 36, 0)),
    crossroads: tri('<path d="M50 34 L50 82 M30 58 L70 58" stroke="' + K + '" stroke-width="8"/>'),
    sideroad: tri('<path d="M50 34 L50 82 M50 58 L72 58" stroke="' + K + '" stroke-width="8"/>'),
    roundaboutahead: tri('<circle cx="50" cy="60" r="14" fill="none" stroke="' + K + '" stroke-width="6"/>' + head(36, 54, 200, K, 0.7) + head(60, 47, 80, K, 0.7) + head(57, 74, 300, K, 0.7)),
    lights: tri('<rect x="40" y="34" width="20" height="46" rx="6" fill="' + K + '"/><circle cx="50" cy="43" r="5" fill="' + R + '"/><circle cx="50" cy="57" r="5" fill="#f5a623"/><circle cx="50" cy="71" r="5" fill="#2ca24f"/>'),
    pedcross: tri(person(50, 60, 1)),
    children: tri(person(42, 60, 0.9) + person(60, 64, 0.75)),
    slippery: tri(car(50, 50, 0.75) + arrow("M38 74 Q44 66 38 60 M62 74 Q56 66 62 60", K, 3)),
    roadworks: tri(person(44, 60, 0.95) + '<path d="M52 72 L66 52" stroke="' + K + '" stroke-width="4"/><path d="M56 80 Q66 68 76 80 Z" fill="' + K + '"/>'),
    narrows: tri(arrow("M36 82 L36 64 L44 52 L44 36 M64 82 L64 64 L56 52 L56 36", K, 6)),
    twoway: tri(arrow("M40 80 L40 46", K, 6) + head(40, 40, 0, K, 0.8) + arrow("M60 36 L60 70", K, 6) + head(60, 76, 180, K, 0.8)),
    bump: tri('<path d="M24 76 Q50 40 76 76 Z" fill="' + K + '"/>'),
    camels: tri('<path d="M28 64 Q30 50 40 52 Q46 38 54 50 Q58 56 64 54 L67 42 Q68 36 74 36 L79 38 L78 42 L74 43 L72 58 Q71 64 66 64 L66 82 L62 82 L61 66 L44 66 L42 82 L38 82 L37 66 Q30 66 28 64 Z" fill="' + K + '"/>'),
    rocks: tri('<path d="M28 82 L28 40 L44 40 Z" fill="' + K + '"/><circle cx="52" cy="54" r="5" fill="' + K + '"/><circle cx="60" cy="66" r="6" fill="' + K + '"/><circle cx="66" cy="78" r="5" fill="' + K + '"/>'),
    descent: tri('<path d="M24 82 L76 82 L24 50 Z" fill="' + K + '"/>' + text("10%", 14, K, 46)),
    keepleft: blue(arrow("M66 34 L38 62", W, 10) + head(33, 67, 225, W, 1.3)),
    turnleft: blue(arrow("M60 78 L60 50 Q60 40 50 40 L38 40", W, 10) + head(30, 40, -90, W, 1.3)),
    uturn: blue(arrow("M38 76 L38 46 Q38 30 52 30 Q66 30 66 46 L66 58", W, 9) + head(66, 66, 180, W, 1.2)),
    speed60: ban(text("60", 34)), speed100: ban(text("100", 30)),
    nocars: ban(car(50, 50, 1.1), true),
    uneven: tri('<path d="M24 72 Q32 60 40 72 Q48 84 56 72 Q64 60 72 72" stroke="' + K + '" stroke-width="7" fill="none"/>'),
    merge: tri(arrow("M44 84 L44 34", K, 7) + arrow("M66 80 L46 58", K, 6)),
    tunnel: tri('<path d="M28 84 L28 62 Q28 42 50 42 Q72 42 72 62 L72 84 L60 84 L60 64 Q60 54 50 54 Q40 54 40 64 L40 84 Z" fill="' + K + '"/>'),
    petrol: info('<rect x="30" y="22" width="40" height="64" rx="5" fill="' + W + '"/><rect x="36" y="30" width="28" height="18" fill="' + B + '"/><path d="M70 40 L78 48 L78 72" stroke="' + W + '" stroke-width="4" fill="none"/>'),
    firstaid: info('<rect x="18" y="18" width="64" height="64" rx="6" fill="' + W + '"/><path d="M58 32 A20 20 0 1 0 58 68 A15 15 0 1 1 58 32 Z" fill="' + R + '"/>'),
    endall: svg('<circle cx="50" cy="50" r="46" fill="' + W + '" stroke="#333" stroke-width="3"/><path d="M22 78 L78 22 M28 84 L84 28 M16 72 L72 16" stroke="#222" stroke-width="4"/>'),
    lanes: info('<path d="M30 86 L30 20 M70 86 L70 20" stroke="' + W + '" stroke-width="5"/><path d="M50 86 L50 20" stroke="' + W + '" stroke-width="4" stroke-dasharray="9 7"/>' + head(40, 26, 0, W, 0.8) + head(60, 26, 0, W, 0.8)),
    warning: tri(text("!", 44, K, 60)),
    sand: tri('<path d="M26 76 Q38 66 50 74 Q62 82 74 70" stroke="' + K + '" stroke-width="5" fill="none"/><path d="M30 62 Q40 54 50 60 Q60 66 70 56" stroke="' + K + '" stroke-width="4" fill="none"/><path d="M36 48 Q44 42 52 48 Q60 52 66 46" stroke="' + K + '" stroke-width="3" fill="none"/>')
  };
  window.DTSIGN = function (id) { return S[id] || ""; };
  window.DTSIGNS = Object.keys(S);
})();
