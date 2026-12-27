<a href="https://nahian-sajid.github.io/hiantra-site/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/hero.svg"><img src="assets/light/hero.svg" width="100%" alt="Nahian Sajid, computer engineer and founder of Hiantra. I build software that listens, sees and answers."></picture></a>

<p align="center">
  <a href="https://nahian-sajid.github.io/hiantra-site/">Hiantra</a> &nbsp;·&nbsp;
  <a href="https://linkedin.com/in/nahiansajid">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:nahiantra@gmail.com">nahiantra@gmail.com</a>
</p>

<p><a href="https://nahian-sajid.github.io/hiantra-site/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-hiantra.svg"><img src="assets/light/card-hiantra.svg" width="50%" alt="Hiantra Receptionist: answers the phone when a business can't"></picture></a><a href="https://nahian-sajid.github.io/nahian-sajid/asl/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-asl.svg"><img src="assets/light/card-asl.svg" width="50%" alt="Two-way ASL translator on a Raspberry Pi 5"></picture></a></p>
<p><a href="https://apps.apple.com/ca/app/vug-social/id1566899770"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-app.svg"><img src="assets/light/card-app.svg" width="50%" alt="VUG Social app: send virtual hugs to friends or strangers"></picture></a><a href="https://givevugs.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-vug.svg"><img src="assets/light/card-vug.svg" width="50%" alt="VUG Social website: a sticker card packed into a link"></picture></a></p>
<p><a href="https://nahian-sajid.github.io/nahian-sajid/computer/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-computer.svg"><img src="assets/light/card-computer.svg" width="100%" alt="A computer from scratch: my own RISC-V processor and operating system, running in your browser"></picture></a></p>
<p><a href="https://nahian-sajid.github.io/nahian-sajid/accelerator/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-npu.svg"><img src="assets/light/card-npu.svg" width="100%" alt="AI accelerator: a small AI chip that reads handwritten digits 18 times faster than the processor it plugs into"></picture></a></p>
<p><a href="https://nahian-sajid.github.io/nahian-sajid/rover/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-rover.svg"><img src="assets/light/card-rover.svg" width="50%" alt="Robot navigation: maps a building it has never seen and finds its way around"></picture></a><a href="https://nahian-sajid.github.io/nahian-sajid/multiplier/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-mult.svg"><img src="assets/light/card-mult.svg" width="50%" alt="Approximate multiplier: 48% less hardware with the same accuracy"></picture></a></p>
<p><a href="https://nahian-sajid.github.io/nahian-sajid/bottling/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-bottling.svg"><img src="assets/light/card-bottling.svg" width="50%" alt="FPGA bottling line: a chip runs the line and a neural network checks each bottle"></picture></a><a href="https://nahian-sajid.github.io/nahian-sajid/pump/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-pump.svg"><img src="assets/light/card-pump.svg" width="50%" alt="Pump digital twin: spots faults early and names them"></picture></a></p>
<p><a href="https://nahian-sajid.github.io/nahian-sajid/carcare/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-carcare.svg"><img src="assets/light/card-carcare.svg" width="50%" alt="CarCare: explains warning lights, finds your parked car and tracks service"></picture></a><a href="https://nahian-sajid.github.io/nahian-sajid/kidney/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-ckd.svg"><img src="assets/light/card-ckd.svg" width="50%" alt="Kidney disease prediction, PC against Raspberry Pi"></picture></a></p>
<p><a href="https://nahian-sajid.github.io/nahian-sajid/camera/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-iot.svg"><img src="assets/light/card-iot.svg" width="50%" alt="Object detection on a Raspberry Pi 4 over MQTT"></picture></a><a href="https://nahian-sajid.github.io/nahian-sajid/testbench/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/card-verify.svg"><img src="assets/light/card-verify.svg" width="50%" alt="SystemVerilog test bench that checks a chip design with random inputs"></picture></a></p>

<a href="https://github.com/nahian-sajid/nahian-sajid/issues/new?title=run+57+x+-83&body=Change+the+two+numbers+in+the+title+%28-128+to+127%29%2C+then+submit."><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/chip.svg"><img src="assets/light/chip.svg" width="100%" alt="A Booth multiplier you can run from this page, showing the latest result"></picture></a>

<p align="center"><a href="https://github.com/nahian-sajid/nahian-sajid/issues/new?title=run+57+x+-83&body=Change+the+two+numbers+in+the+title+%28-128+to+127%29%2C+then+submit."><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/button.svg"><img src="assets/light/button.svg" width="260" alt="Run your own numbers"></picture></a></p>

<details>
<summary><b>How the multiplier works</b></summary>
<br>

Booth recoding turns the 8-bit multiplier $b$ into four digits, so there are four rows to add instead of eight:

```math
d_i = b_{2i-1} + b_{2i} - 2b_{2i+1}, \qquad a \times b = \sum_{i=0}^{3} d_i \, a \, 4^i
```

Neural networks can live with small errors, so the five lowest columns are never computed. They are fixed at `10000`, and the hardware that would have worked them out is gone.

| After synthesis | Exact radix-4 | Approximate |
|---|---:|---:|
| Area | 537.5 µm² | **473.0 µm²** |
| Power | 0.08252 mW | **0.07325 mW** |
| Delay | **0.81 ns** | 0.87 ns |
| Accuracy, approximate in the last layer | 96% | 95% |
| Accuracy, approximate in every layer | 96% | 84% |

That was the first version, a five-person team project in Verilog. In 2026 I found two mistakes in it and [built a new one](https://github.com/nahian-sajid/multiplexerbooth) that keeps the accuracy in every layer. What runs here is a Python model of it, [`booth.py`](booth.py), checked on every possible input. [Read the report](https://github.com/nahian-sajid/nahianport/blob/main/public/projects/booth-multiplier/Approximate-Radix-4-Booth-Multiplier.pdf).

</details>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/stack.svg"><img src="assets/light/stack.svg" width="100%" alt="Stack from silicon up to AI agents"></picture>

<details>
<summary><b>Inside the ASL translator</b></summary>
<br>

```mermaid
flowchart LR
  subgraph a[Signs to English]
    cam[Camera] --> mp[MediaPipe landmarks] --> clf[Sign classifier] --> en[English text]
  end
  subgraph b[English to signs]
    mic[Microphone] --> vosk[Vosk speech to text] --> gloss[ASL grammar rules] --> clips[Signed animation]
  end
```

Everything runs on the Pi with no internet. It answers in 1 to 3 seconds and lasts over 2 hours on battery.

</details>

<details>
<summary><b>What the signal at the top says</b></summary>
<br>

Each character is one start bit (low), eight data bits with the lowest first, then one stop bit (high). Read them off and you get `53 41 59 20 48 49 3A 29`, which is `SAY HI:)`. If you worked it out yourself, [email me](mailto:nahiantra@gmail.com?subject=HI%3A%29).

</details>

<sub>Every graphic is hand-written SVG, drawn by <a href="gen.py">gen.py</a>.</sub>
