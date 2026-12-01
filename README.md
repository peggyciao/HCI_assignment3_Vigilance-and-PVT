# HCI_assignment3_Vigilance-and-PVT_115034575
In this project, I design a interactive experiment to measure sustained attention and alertness.

## Project Overview

In this project, I designed an interactive driving simulation to measure sustained attention and alertness based on the Psychomotor Vigilance Test (PVT). I also incorporated Fitts’s Law to explore how brake pedal size and movement distance affect interaction performance.

## Quick Access

- [Play Brake Alert – Interactive Web Demo](https://peggyciao.github.io/HCI_assignment3_Vigilance-and-PVT_115034575/Brake_Alert_V3.html)
- [Assignment Report (PDF)](./HCI_張_巧佩_Assignment3.pdf)
- [Demo Video (YouTube)](https://youtu.be/4Wc_oPiDG28)

The interactive experiment runs directly in your browser. No installation or download is required. For the best experience, please use Google Chrome on a desktop or laptop.

## Task 1 – Baseline PVT Experiment

A three-minute PVT experiment was conducted using PsyToolkit. The raw data were analyzed using Python to calculate the seven standard PVT metrics.

- [Raw Experimental Data](./pvtb.data.2026-115034575.txt)
- [Python Analysis Code](./task1_pvt_analysis.py)
- [PVT Summary Results](./task1_pvt_summary.csv)
- [Trial-by-Trial Results](./task1_pvt_trials.csv)

To reproduce the analysis, download the Python script and raw data into the same folder and run `python task1_pvt_analysis.py`. The script automatically generates two CSV files.

## Task 2 – Brake Alert: Interactive Driving Simulation

Brake Alert is a web-based driving simulation with two experimental modes:

- **Mode A – PVT:** Click the brake pedal as soon as the car ahead turns on its brake lights.
- **Mode B – Fitts’s Law:** Move the cursor from the accelerator to the brake pedal when the brake lights appear. Different pedal sizes and distances are tested.

Both modes provide performance feedback and allow users to export their experimental data as CSV files.

### How to Run

1. Download [Brake_Alert_V3.html](./Brake_Alert_V3.html).
2. Open the downloaded HTML file in Google Chrome.
3. Enter the participant ID and select an experimental mode.
4. Complete the experiment and export the results.

No additional software or packages are required.

## Report and Demo Video

- [Assignment Report (PDF)](./HCI_張_巧佩_Assignment3.pdf)
- [Task 2 – Demo Video (YouTube)](https://youtu.be/4Wc_oPiDG28)

The report includes the design rationale, experimental methods, performance metrics, results, and discussion.
