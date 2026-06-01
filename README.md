# Formula 1 Telemetry Analysis & Spatiotemporal Visualization Suite

A lightweight Python engineering suite designed to parse, synchronize, and visualize high-frequency Formula 1 timing and vehicle telemetry data. This application processes multi-channel streams into clear analytical graphs and real-time, time-accurate spatiotemporal "Ghost Car" track animations.

---

## 🚀 Features

* **High-Frequency Single Driver Telemetry:** Maps instant car speed against absolute track distance to locate precise braking thresholds and apex speeds.
* **Synchronized Multi-Panel Driver Inputs:** Builds a vertically stacked 3-panel layout tracking Speed, Throttle %, and Brake status simultaneously over a unified distance axis.
* **Spatiotemporal Throttle Mapping:** Transforms raw spatial $[X, Y]$ telemetry coordinates into a continuous circuit map overlay, utilizing a color heatmap to highlight throttle application zones.
* **Real-Time Ghost Car Tracker (Added 1.2):** Establishes a uniform timeline using linear interpolation to sync asynchronous rival driver coordinates into an active "Ghost Car" animation.
* **Live Stopwatch Integration (Added 1.2):** Features an active digital clock overlay (`MM:SS:ms`) syncing seamlessly up to the true qualification lap times (~1:2x:xxx).
* **Automated Data Cache Handler:** Includes a directory health-check system that automatically creates, manages, and routes network API requests through a local data layer to prevent server timeouts.

---

## 🛠️ How It Works

1. **Initialization:** The script runs local directory validation checks to safely instantiate the `f1_cache` repository if it is missing.
2. **Session Ingestion:** Fetches real-time or historical qualification/race data strings directly from the server based on specific parameters (Year, Circuit, Session Type).
3. **Data Alignment & Interpolation:** Implements `numpy.interp` mathematical routines to align asynchronous telemetry packets into a uniform 0.1-second chronological timeline.
4. **Dynamic Visualization:** Uses `matplotlib.animation.FuncAnimation` to stream synchronized positional coordinates across the spatial track coordinates.

---

## 💻 Installation and Execution

To run these visualization modules locally, ensure you have your Python environment ready and install the required dependencies:

```bash
# Install required packages
pip install fastf1 pandas matplotlib numpy

# Execute the main live tracker application
python Ghost_Car_Tracker.py
