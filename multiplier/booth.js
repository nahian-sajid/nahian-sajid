// The multiplier from github.com/nahian-sajid/multiplexerbooth, bit for bit.
const Booth = (() => {
  const FILL = [0, 1, 2, 6, 12, 31, 63, 127, 255], SIZE = [2702, 2688, 2662, 2398, 2290, 1852, 1644, 1408, 1148];
  const digits = a => [0, 1, 2, 3].map(i => { const t = (a & 255) << 1 >> 2 * i & 7, low = t & 1, mid = t >> 1 & 1, high = t >> 2; const size = low !== mid ? 1 : mid !== high ? 2 : 0; return { size, neg: high && size ? 1 : 0 }; });
  function rows(a, b) { return digits(a).map(({ size, neg }, i) => ({ digit: neg ? -size : size, neg, value: (neg ? ~(size * b) : size * b) * 4 ** i, place: 2 * i })); }
  function product(a, b, cut) { let t = 0; for (const r of rows(a, b)) { t += r.value >> cut << cut; if (r.place >= cut) t += r.neg << r.place; } return t + (a ? FILL[cut] : 0); }
  function old(a, b) { let t = 0; digits(a).forEach(({ size, neg }, i) => { let v = (neg ? -size : size) * b; v = ((v + 256) % 512 + 512) % 512 - 256; t += v * 4 ** i >> 5 << 5; }); return (t << 16 >> 16) + 16; }
  const tables = {};
  function table(kind) { if (!tables[kind]) { const t = tables[kind] = new Int32Array(65536), f = kind === "old" ? old : (a, b) => product(a, b, +kind); for (let a = 0; a < 256; a++) for (let b = 0; b < 256; b++) t[a << 8 | b] = f(a - 128, b - 128); } return tables[kind]; }
  return { FILL, SIZE, rows, product, old, table };
})();
if (typeof module !== "undefined") module.exports = Booth;
