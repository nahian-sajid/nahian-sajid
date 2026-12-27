// English to ASL order and back. Follows the rules in the project's core/ folder.
const T = (() => {
  const set = s => new Set(s.split(" "));
  const WH = set("who what where when why how which"), AUX = set("is are am was were do does did will would can could have has had be been"), SKIP = set("a an the to of for"), WHEN = set("today tomorrow yesterday now later"), NEG = set("not never no");
  const SHORT = { "can't": "can not", cannot: "can not", "won't": "will not", "i'm": "i am", "let's": "we" };
  const IRREG = { went: "go", gone: "go", goes: "go", ate: "eat", eaten: "eat", came: "come", said: "say", saw: "see", forgot: "forget", drank: "drink", gave: "give", got: "get", bought: "buy", made: "make", knew: "know", thought: "think", found: "find", told: "tell", wrote: "write", took: "take", met: "meet", understood: "understand", felt: "feel" };
  const SAME = { hi: "HELLO", hey: "HELLO", thank: "THANK_YOU", thanks: "THANK_YOU", i: "ME", mine: "MY", job: "WORK", food: "EAT", mom: "MOTHER", mum: "MOTHER", us: "WE", him: "HE", them: "THEY", men: "MAN", women: "WOMAN", yours: "YOUR", yeah: "YES", nope: "NO" };
  const NUM = "zero one two three four five six seven eight nine ten".split(" ");
  let has = () => false;
  const sign = w => SAME[w] || (has(w.toUpperCase()) ? w.toUpperCase() : null);
  function find(w) {
    w = IRREG[w] || w; const tries = [w];
    if (/ing$/.test(w) && w.length > 4) { const b = w.slice(0, -3); tries.push(b, b + "e", b.slice(0, -1)); }
    if (/ied$|ies$/.test(w)) tries.push(w.slice(0, -3) + "y");
    if (/ed$/.test(w)) tries.push(w.slice(0, -2), w.slice(0, -1), w.slice(0, -3));
    if (/s$/.test(w) && w.length > 3) tries.push(w.slice(0, -1));
    for (const t of tries) { const s = t.length > 1 || t === "i" ? sign(t) : null; if (s) return s; }
    return null;
  }
  function toASL(text) {
    if (/^\W*((hello|hi|hey)\W+)?how are you( doing)?\W*$/i.test(text)) return { out: [...(/^\W*h[ei]/i.test(text) ? ["HELLO"] : []), "HOW", "YOU"].map(w => ({ word: w, signs: [w] })), why: ["Small words like “are” are left out."] };
    let s = " " + text.toLowerCase().replace(/[’`]/g, "'") + " ";
    s = s.replace(/thank you/g, "thanks");
    for (const k in SHORT) s = s.replaceAll(` ${k} `, ` ${SHORT[k]} `);
    s = s.replace(/n't\b/g, " not").replace(/'(m|re|s|ve|ll|d)\b/g, "").replace(/[^a-z0-9\s]/g, " ");
    const words = s.trim().split(/\s+/).filter(Boolean).map(w => NUM[w] && /^\d+$/.test(w) ? NUM[w] : w).slice(0, 14);
    const when = words.filter(w => WHEN.has(w)), neg = words.some(w => NEG.has(w)), alone = words.length === 1;
    const core = words.filter(w => alone || !(WHEN.has(w) || NEG.has(w) || SKIP.has(w) || AUX.has(w)));
    const ask = alone ? [] : core.filter(w => WH.has(w)), rest = alone ? (when.length ? [] : core) : core.filter(w => !WH.has(w));
    const order = [...when, ...rest, ...(neg && !alone ? ["no"] : []), ...ask], why = [];
    if (when.length && rest.length && words.indexOf(when[0]) > 0) why.push("The time goes first.");
    if (ask.length && rest.length) why.push("The question word goes last.");
    if (words.some(w => AUX.has(w) || SKIP.has(w)) && !alone) why.push("Small words like “do” and “the” are left out.");
    if (neg && rest.length) why.push("“Not” becomes NO, near the end.");
    const out = order.map(w => { const g = find(w); if (w === "she" || w === "her") return { word: "SHE", signs: ["HE"] }; return g ? { word: g.replace("_", " "), signs: [g] } : { word: w.toUpperCase(), signs: [...w.toUpperCase()].filter(c => /[A-Z]/.test(c)), spelled: true }; }).filter(o => o.signs.length);
    const sp = out.filter(o => o.spelled && o.word.length > 1); if (sp.length) why.push(sp.length === 1 ? `${sp[0].word} isn't in its dictionary, so it's spelled letter by letter.` : `${sp.map(o => o.word).join(" and ")} aren't in its dictionary, so they're spelled out.`);
    return { out, why };
  }
  const BE = { i: "am", you: "are", we: "are", they: "are", he: "is", she: "is" };
  function toEnglish(tokens) {
    if (!tokens.length) return "";
    let w = tokens.map(t => t === "ME" ? "i" : t.toLowerCase().replace("_", " ")); const n = w.length;
    if (n > 1 && WHEN.has(w[0])) w.push(w.shift());
    if (n > 1 && WH.has(w[w.length - 1])) w.unshift(w.pop());
    if (WH.has(w[0]) && w.length > 2 && BE[w[1]]) w = [w[0], BE[w[1]], w[1], w[2].replace(/([^eo])e$/, "$1") + "ing", ...w.slice(3)];
    w = w.map((x, i) => x === "i" ? i ? w[i - 1] === "am" ? "I" : "me" : "I" : x);
    const s = w.join(" "); return s[0].toUpperCase() + s.slice(1) + (WH.has(w[0]) ? "?" : ".");
  }
  return { toASL, toEnglish, use: f => has = f };
})();
if (typeof module !== "undefined") module.exports = T;
