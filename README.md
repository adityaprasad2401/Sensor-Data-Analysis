# 🌡️ Thermal Sensor Analysis & Visualization
**Automated Overheat Detection with Matplotlib**

## 📊 Project Overview
This Python project simulates industrial machine temperature monitoring. It generates synthetic sensor data with realistic noise, detects the exact moment a system enters a "Critical Overheat" state (60°C), and provides a visual breakdown of the failure event.

## 🛠️ Key Technical Features
* **Stochastic Simulation:** Uses `numpy.random.normal` to simulate real-world sensor jitter and signal noise.
* **Automated Detection:** Implements logic to find the first instance of a threshold breach.
* **Advanced Visualization:** * Plots a temperature profile over time using `Matplotlib`.
    * Includes a **Critical Limit** baseline for safety context.
    * Features a dynamic **Annotation Arrow** that points specifically to the failure point.

## 🚀 Libraries Used
* **NumPy:** For data generation and array manipulation.
* **Matplotlib:** For professional-grade engineering plots.

## 📈 Sample Output
The script generates a graph showing a linear temperature rise, a red dashed line at 60°C, and a "Critical Overheat!" label at the precise intersection point.

## 📂 File Structure
* `thermal_failure_detector.py`: The main analysis and plotting script.
* `README.md`: Project documentation.