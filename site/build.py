"""Wraps each project's body.html in the shared page: python site/build.py"""
from pathlib import Path
ROOT = Path(__file__).parent.parent
PAGES = [
    ("computer", "A computer from scratch", "A RISC-V processor and an operating system, both written from scratch and running in your browser."),
    ("accelerator", "AI accelerator", "Draw a digit and watch a home-made AI chip race the processor it is plugged into."),
    ("asl", "Two-way ASL translator", "Type a sentence and watch it signed, or sign to your camera and read it in English."),
    ("rover", "Robot navigation", "A robot maps a building it has never seen and finds its way around. Send it somewhere, or drop a box in front of it."),
    ("multiplier", "Approximate multiplier", "Draw a digit, take half the multiplier away and see if a neural network can still read it."),
    ("bottling", "FPGA bottling line", "A chip runs the line and a neural network checks each bottle. Try to break the controller while it works."),
    ("pump", "Pump digital twin", "Give a pump a fault and see how early a trained model notices. It runs in your browser."),
    ("carcare", "CarCare", "Scan a dashboard light, park a car and find your way back. Then open the real app."),
    ("kidney", "Kidney disease prediction", "Shrink a neural network, train it live and time it on your own device."),
    ("camera", "Camera that reports in", "Object detection that runs on the device and sends only the results."),
    ("testbench", "Chip test bench", "Break a chip on purpose, then see how fast a test bench catches it."),
]
URL = "https://nahian-sajid.github.io/nahian-sajid"
for i, (slug, name, desc) in enumerate(PAGES):
    nslug, nname, _ = PAGES[(i + 1) % len(PAGES)]
    body = (ROOT / slug / "body.html").read_text()
    (ROOT / slug / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} | Nahian Sajid</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{name}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{URL}/{slug}/">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect x='6' y='4' width='20' height='24' rx='3' fill='%2317784a'/%3E%3Cpath d='M2 10h4M2 16h4M2 22h4M26 10h4M26 16h4M26 22h4' stroke='%2317784a' stroke-width='3'/%3E%3C/svg%3E">
<link rel="stylesheet" href="../site/page.css">
</head>
<body>
<header class="wrap top"><a href="https://github.com/nahian-sajid"><strong>Nahian Sajid</strong></a><a href="mailto:nahiantra@gmail.com">Email me</a></header>
{body}
<footer class="next"><div class="wrap"><p class="soft">Next project</p><a href="../{nslug}/">{nname}</a></div></footer>
</body>
</html>
""")
