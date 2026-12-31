# Automated CNC G-Code Generator & Machining Cost Estimator

An interactive web application built with **Python** and **Streamlit** that automates CNC G-code/M-code generation and estimates per-part machining cost in INR (₹). Designed to bridge CAD/CAM manufacturing fundamentals with fast, repeatable process planning.

## Key Features
- **Automated G-Code & M-Code Generation:** Generates structured CNC programs including standard safety blocks (`G54`, `G21`, `G17`, safe Z-retract) and machining toolpaths.
- **Cycle Time Calculation:** Computes cutting time based on path length and feed rate (`L_cut / Feed Rate`), plus rapid movement and batch-amortized setup time.
- **Machining Cost Estimation (₹):** Calculates per-part cost using machine hourly rates (`₹/hr`), tooling allowances, and batch size inputs.
- **Modular Architecture:** Clean separation of UI (`app.py`), toolpath generation (`gcode_engine.py`), costing logic (`cost_engine.py`), and helper utilities (`utils.py`).

## Project Structure
```text
cnc-gcode-estimator/
├── app.py              # Streamlit web interface
├── gcode_engine.py     # CNC G-code and M-code generation logic
├── cost_engine.py      # Cycle time and machining cost calculations
├── utils.py            # Shared helper functions
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## How to Run Locally
1. **Clone the repository:**
   ```bash
   git clone https://github.com/yash-tyagi-01/cnc-gcode-estimator.git
   cd cnc-gcode-estimator
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

## Tech Stack
- **Language:** Python
- **Frontend / UI:** Streamlit
- **Domain:** CNC Machining, G & M Programming, Process Planning & Cost Estimation

---
*Developed by [Yash Tyagi](https://github.com/yash-tyagi-01) — B.Tech Mechanical Engineering, NIT Kurukshetra*
