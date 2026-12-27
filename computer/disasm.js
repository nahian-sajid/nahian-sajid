// Turns a RISC-V instruction back into something readable.
const disasm = (() => {
  const R = "zero ra sp gp tp t0 t1 t2 s0 s1 a0 a1 a2 a3 a4 a5 a6 a7 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 t3 t4 t5 t6".split(" ");
  const A = ["add", "sll", "slt", "sltu", "xor", "srl", "or", "and"], M = ["mul", "mulh", "mulhsu", "mulhu", "div", "divu", "rem", "remu"], B = { 0: "beq", 1: "bne", 4: "blt", 5: "bge", 6: "bltu", 7: "bgeu" }, L = { 0: "lb", 1: "lh", 2: "lw", 4: "lbu", 5: "lhu" }, C = { 0x300: "mstatus", 0x304: "mie", 0x305: "mtvec", 0x341: "mepc", 0x342: "mcause", 0xB00: "mcycle" };
  const hex = n => "0x" + (n >>> 0).toString(16);
  return Object.assign((i, pc) => {
    const op = i & 127, d = R[i >> 7 & 31], f = i >> 12 & 7, a = R[i >> 15 & 31], b = R[i >> 20 & 31], imm = i >> 20, f7 = i >>> 25;
    switch (op) {
      case 0x37: return `lui ${d}, ${hex(i >>> 12)}`;
      case 0x17: return `auipc ${d}, ${hex(i >>> 12)}`;
      case 0x6F: { const o = (i >> 31 << 20) | (i & 0xFF000) | (i >> 9 & 0x800) | (i >> 20 & 0x7FE); return d === "zero" ? `j ${hex(pc + o)}` : `jal ${hex(pc + o)}`; }
      case 0x67: return a === "ra" && d === "zero" ? "ret" : `jalr ${d}, ${imm}(${a})`;
      case 0x63: { const o = (i >> 31 << 12) | (i << 4 & 0x800) | (i >> 20 & 0x7E0) | (i >> 7 & 0x1E); return B[f] ? `${B[f]} ${a}, ${b}, ${hex(pc + o)}` : "?"; }
      case 0x03: return L[f] ? `${L[f]} ${d}, ${imm}(${a})` : "?";
      case 0x23: return `${["sb", "sh", "sw"][f] || "?"} ${b}, ${(i >> 25 << 5) | (i >> 7 & 31)}(${a})`;
      case 0x13: if (i === 0x13) return "nop"; if (f === 0 && a === "zero") return `li ${d}, ${imm}`; if (f === 0 && !imm) return `mv ${d}, ${a}`; return f === 1 || f === 5 ? `${f === 1 ? "slli" : f7 ? "srai" : "srli"} ${d}, ${a}, ${imm & 31}` : `${A[f] === "sltu" ? "sltiu" : A[f] + "i"} ${d}, ${a}, ${imm}`;
      case 0x33: return `${f7 === 1 ? M[f] : f7 ? f ? "sra" : "sub" : A[f]} ${d}, ${a}, ${b}`;
      case 0x73: return f ? `csrr${"wsc"[(f & 3) - 1] || ""} ${C[i >>> 20] || hex(i >>> 20)}` : { 0x73: "ecall", 0x100073: "ebreak", 0x30200073: "mret", 0x10500073: "wfi" }[i] || "?";
      case 0x0F: return "fence";
      default: return "?";
    }
  }, { names: R });
})();
if (typeof module !== "undefined") module.exports = disasm;
