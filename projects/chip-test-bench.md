# Chip test bench

<picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/card-verify.svg"><img src="../assets/light/card-verify.svg" width="520" alt="Waveforms and a scoreboard checking each result"></picture>

A SystemVerilog environment that tests a chip design by itself. Built with QuestaSim and shell scripts, October to November 2025.

```mermaid
flowchart LR
  gen[Generator] --> drv[Driver] --> dut[Chip under test] --> mon[Monitor] --> sb[Scoreboard]
```

- **Generator** makes random inputs and corner cases.
- **Driver** feeds them to the design.
- **Monitor** watches what comes out.
- **Scoreboard** works out the right answer and compares, so no expected values are typed in by hand.

One script runs the whole regression.

[Back to my profile](https://github.com/nahian-sajid)
