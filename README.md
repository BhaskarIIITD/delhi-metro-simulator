# 🚇 Delhi Metro Simulator

A Python-based Delhi Metro journey planner that computes the **shortest route** between any two stations using **BFS (Breadth-First Search)** algorithm, along with fare estimation and real-time train schedules.

---

## ✨ Features

- 🗺️ **Journey Planner** — Find shortest path between any two stations
- ⏱️ **Metro Timings** — Get next train time based on peak/off-peak hours
- 💰 **Fare Estimation** — Auto-calculated based on number of stations
- 🔄 **Interchange Detection** — Detects line changes mid-journey
- 📅 **Train Schedule** — Shows next 3 upcoming trains

---

## 🛠️ Tech Stack

- **Language:** Python (No external libraries)
- **Algorithm:** BFS (Breadth-First Search) for shortest path
- **Data:** Real Delhi Metro station data (Blue & Magenta Line)
- **File Handling:** Custom `.txt` based metro data loader

---

## 🚀 How to Run

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/delhi-metro-simulator.git
cd delhi-metro-simulator
```

2. Run the simulator:
```bash
python metro_simulator.py
```

3. Choose an option:
```
1 → Check next metro timing at any station
2 → Plan a journey (source → destination)
```

> ⚠️ Enter station names exactly as shown (e.g., `Rajiv Chowk`, not `rajiv chowk`)

---

## 📊 How It Works

```
User enters Source & Destination
        ↓
BFS explores the metro graph
        ↓
Shortest path (min stations) found
        ↓
Travel time + Fare calculated
        ↓
Interchange points detected
        ↓
Full journey plan displayed
```

---

## 📁 File Structure

```
delhi-metro-simulator/
│
├── metro_simulator.py   # Main program
├── metro_data.txt       # Station data (Blue + Magenta lines)
└── README.md            # Documentation
```

---

## 📌 Assumptions

| Parameter | Value |
|---|---|
| Fare | ₹1 per station |
| Off-peak frequency | Every 8 minutes |
| Peak hours (8–10 AM, 5–7 PM) | Every 4 minutes |
| Metro hours | 6:00 AM – 11:00 PM |
| Travel time per station | 2–4 minutes (estimated) |

---

## 👨‍💻 Author

**Bhaskar Narayan**
CS @ IIITD '29 | [LinkedIn](https://www.linkedin.com/in/bhaskar-narayan-1a140635b)
