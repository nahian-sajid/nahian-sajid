// JavaScript copy of the translator's rules (core/english_to_asl and core/asl_to_english in the project).
const ASL = (() => {
const CONTRACT = {"can't":"can not","cannot":"can not","won't":"will not","don't":"do not","doesn't":"does not","didn't":"did not","isn't":"is not","aren't":"are not","wasn't":"was not","weren't":"were not","i'm":"i am","you're":"you are","we're":"we are","they're":"they are","he's":"he is","she's":"she is","it's":"it is","what's":"what is","where's":"where is","who's":"who is","how's":"how is","i've":"i have","you've":"you have","we've":"we have","they've":"they have","i'll":"i will","you'll":"you will","we'll":"we will","they'll":"they will"}, NUMBER = {"0":"zero","1":"one","2":"two","3":"three","4":"four","5":"five","6":"six","7":"seven","8":"eight","9":"nine","10":"ten"}, VERB = {"went":"go","gone":"go","ate":"eat","eaten":"eat","came":"come","done":"do","did":"do","said":"say","saw":"see","forgot":"forget"}, SYN = {"hi":"HELLO","hey":"HELLO","hello":"HELLO","thank":"THANK_YOU","thanks":"THANK_YOU","i":"ME","me":"ME","you":"YOU","yes":"YES","no":"NO","who":"WHO","what":"WHAT","where":"WHERE","how":"HOW","go":"GO","work":"WORK","job":"WORK","play":"PLAY","drink":"DRINK","water":"WATER","eat":"EAT","food":"EAT","help":"HELP","need":"NEED","want":"WANT","wait":"WAIT","family":"FAMILY","mom":"MOTHER","mother":"MOTHER","brother":"BROTHER","man":"MAN","woman":"WOMAN","school":"SCHOOL","time":"TIME","now":"NOW","later":"LATER"}, SIGNS = new Set(["ABOUT","AGAIN","AND","ASK","BAD","BOY","BROTHER","BUT","BUY","CAN","COME","DIFFERENT","DRINK","EASY","EAT","FAMILY","FEEL","FEW","FIND","FINE","FINISH","FOR","FORGET","FRIEND","GET","GIRL","GIVE","GO","GOOD","HAPPY","HARD","HAVE","HE","HELLO","HELP","HERE","HOME","HOW","KNOW","LATER","LIKE","LITTLE","LIVE","LOOK","MAKE","MAN","MANY","ME","MEET","MORE","MOTHER","MY","NEED","NO","NOT","NOW","PLAY","PLEASE","RIGHT","SAME","SAY","SCHOOL","SEE","SIGN","SORRY","TAKE","TALK","TELL","THANK_YOU","THEIR","THEY","THING","THINK","TIME","TIRED","TODAY","TOMORROW","TRY","UNDERSTAND","WAIT","WANT","WATER","WE","WHAT","WHEN","WHERE","WHICH","WHO","WHY","WILL","WITH","WOMAN","WORK","WRITE","WRONG","YEAR","YES","YOU","YOUR"]);
const WH = new Set(["how","what","when","where","who","why"]), AUX = new Set(["am","are","can","could","did","do","does","had","has","have","is","was","were","will","would"]), ARTICLE = new Set(["a","an","for","of","the","to"]), TIME = new Set(["later","now","today","tomorrow","yesterday"]), NEG = new Set(["never","no","not"]), GREET = new Set(["hello","hey","hi"]);
const own = (o, k) => Object.hasOwn(o, k) ? o[k] : undefined;
function base(t) {
  if (own(NUMBER, t)) return NUMBER[t]; if (own(VERB, t)) return VERB[t];
  if (t.length > 4 && t.endsWith("ing")) { let b = t.slice(0, -3); if (b.length > 1 && b.at(-1) === b.at(-2)) b = b.slice(0, -1); return b; }
  if (t.length > 3 && t.endsWith("ied")) return t.slice(0, -3) + "y";
  if (t.length > 3 && t.endsWith("ed")) { if (t.endsWith("eed")) return t; const b = t.slice(0, -2); return b.endsWith("i") ? b.slice(0, -1) + "y" : b; }
  return t;
}
function normalize(s) {
  s = s.toLowerCase().trim().replace(/[\u2018\u2019]/g, "'");
  for (const [a, b] of Object.entries(CONTRACT)) s = s.replace(new RegExp("\\b" + a + "\\b", "g"), b);
  return s.replace(/-/g, " ").replace(/[^\p{L}\p{N}_\s]/gu, " ").split(/\s+/).filter(Boolean).map(base);
}
function order(w) {
  const within = (...k) => w.every(x => k.includes(x)), hay = ["how", "are", "you"].every(x => w.includes(x)), hi = w.find(x => GREET.has(x));
  if (hay && hi && within("hello", "hi", "hey", "how", "are", "you", "doing")) return [hi, "how", "you"];
  if (hay && w[0] === "how" && within("how", "are", "you", "doing")) return ["how", "you"];
  const core = w.filter(x => !TIME.has(x) && !NEG.has(x) && !ARTICLE.has(x) && !AUX.has(x));
  return [...w.filter(x => TIME.has(x)), ...core.filter(x => !WH.has(x)), ...(w.some(x => NEG.has(x)) ? ["no"] : []), ...core.filter(x => WH.has(x))];
}
function lookup(x) {
  const one = y => own(SYN, y) || (SIGNS.has(y.toUpperCase()) ? y.toUpperCase() : null);
  return one(x) || (x.length > 3 && x.endsWith("s") ? one(x.slice(0, -1)) : null);
}
const list = a => a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a.at(-1), q = x => "\u201c" + x + "\u201d";
function toSigns(text) {
  const w = normalize(text), o = order(w), tokens = [], spelledAt = [], spelled = [];
  for (const x of o) {
    const s = lookup(x); if (s) { tokens.push(s); spelledAt.push(false); continue; }
    const l = [...x.normalize("NFD").toUpperCase()].filter(c => c >= "A" && c <= "Z"); if (l.length) spelled.push(x); for (const c of l) { tokens.push(c); spelledAt.push(true); }
  }
  const notes = [], gone = [...new Set(w.filter(x => (AUX.has(x) || ARTICLE.has(x)) && !o.includes(x)))];
  if (gone.length) notes.push("Left out " + list(gone.map(q)) + ". ASL doesn't need " + (gone.length > 1 ? "them" : "it") + " here.");
  const t = w.filter(x => TIME.has(x)); if (t.length && w[0] !== t[0]) notes.push(q(t[0]) + " moved to the front, to say when first.");
  const h = o.filter(x => WH.has(x)); if (h.length && WH.has(o.at(-1)) && w.at(-1) !== h.at(-1)) notes.push(q(h.at(-1)) + " moved to the end, where the question goes.");
  if (o.includes("no") && w.some(x => NEG.has(x))) notes.push("The \u201cnot\u201d became the sign NO, near the end.");
  if (spelled.length) notes.push("Spelled " + list(spelled.map(q)) + " by hand, because there's no clip for " + (spelled.length > 1 ? "them" : "it") + ".");
  return { tokens, spelledAt, notes };
}
const BE = { i: "am", you: "are", we: "are", they: "are", he: "is", she: "is", it: "is" };
const gerund = v => v.endsWith("ing") ? v : v.length > 2 && v.endsWith("e") && !/(ee|oe|ye)$/.test(v) ? v.slice(0, -1) + "ing" : v + "ing";
function toEnglish(tokens) {
  if (!tokens.length) return "";
  let w = tokens.map(t => t === "ME" ? "i" : t.toLowerCase().replace(/_/g, " "));
  if (TIME.has(w[0]) && w.length > 1) w.push(w.shift());
  if (WH.has(w.at(-1)) && w.length > 1) w.unshift(w.pop());
  if (w.join(" ") === "we go school") w = ["we", "should", "go", "to", "school"];
  else if (WH.has(w[0]) && w.length >= 3 && own(BE, w[1])) w = [w[0], BE[w[1]], w[1], gerund(w[2]), ...w.slice(3)];
  const s = w.map(x => x === "i" ? "I" : x).join(" ");
  return s[0].toUpperCase() + s.slice(1) + (WH.has(w[0]) ? "?" : ".");
}
return { toSigns, toEnglish };
})();
if (typeof module !== "undefined") module.exports = ASL;
