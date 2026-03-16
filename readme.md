
# ✈️ **Flight Deal Engine**  
A modular, provider‑agnostic flight‑deal discovery tool with curated destination rules, wildcard spontaneous‑travel search, Playwright‑powered scraping, and a polished CLI experience using Rich progress bars and spinners.


## 🌟 **Overview**
The Flight Deal Engine is a command‑line tool that finds real‑time flight deals using a modular provider system. It supports:

- **Curated destination rules** (city + target price)  
- **Wildcard spontaneous‑travel search** (find cheap flights anywhere)  
- **Real scraping via Playwright**  
- **Config‑driven architecture**  
- **Rich‑powered CLI animations** (spinners + progress bars)  


## 🚀 **Features**
- **Provider‑agnostic architecture**  
  Swap out flight data sources without changing the engine.

- **Curated deal search**  
  Define destinations with target prices and scan them automatically.

- **Wildcard search**  
  Find cheap flights to *any* destination with a single call.

- **Playwright scraping**  
  Extract real prices directly from Google Flights.

- **Config‑driven design**  
  Airports, destinations, and wildcard rules live in simple config files.

- **Polished CLI experience**  
  - Spinner while scraping  
  - Progress bars for curated + wildcard searches  
  - Clean, minimal output suitable for piping or UI integration


## 📁 **Project Structure**
```
flight_deal_engine/
│
├── deal_engine.py          # Core curated + wildcard logic
├── providers/
│   ├── base.py             # Provider interface
│   └── google_flights.py   # Playwright-powered provider
│
├── destinations.py         # Destination + wildcard dataclasses
├── config/
│   ├── curated.json        # List of curated destinations
│   └── wildcard.json       # Wildcard rules
│
├── cli.py                  # Command-line entry point
└── README.md               # Documentation
```


## ⚙️ **Installation**
Install dependencies:

```
pip install -r requirements.txt
```


## 🧠 **How It Works**

### **1. Provider Layer**
All flight data comes from a provider implementing:

```python
search(origin, destination, max_price, limit)
```

The included provider uses **Playwright** to scrape Google Flights in real time.

### **2. Curated Deals**
You define destinations like:

```json
{
  "city": "Paris",
  "airport": "CDG",
  "target_price": 450
}
```

The engine checks each destination and returns deals below your target price.

### **3. Wildcard Deals**
Wildcard mode ignores destinations entirely and finds cheap flights to *anywhere*:

```json
{
  "enabled": true,
  "max_price": 200,
  "max_results": 10
}
```

This is the foundation for a “spontaneous travel” engine.

### **4. CLI Polish**
The engine uses **Rich** to display:

- A spinner while scraping  
- A progress bar for curated destinations  
- A progress bar for wildcard search  

This gives the tool a clean, professional feel.


## 🖥️ **Usage**

### **Run search**
```
This will execute both curated and wildcard searches based on your config files.

python main.py
```


## 📊 **Example Output**
```
Checking curated destinations from MCO... ━━━━━━━━━━━━━━━ 100%
Searching wildcard deals from MCO...      ━━━━━━━━━━━━━━━ 100%

Found 7 deals:

• Paris (CDG) — $412 — Delta — link
• Denver (DEN) — $89 — Frontier — link
• Chicago (ORD) — $102 — United — link
...
```


## 🧩 **Design Decisions**

### **Why Playwright?**
- Real prices  
- No API rate limits  
- Works even when APIs don’t  
- Easy to swap out later for a paid API

### **Why a provider interface?**
Keeps the engine clean and future‑proof.  
You can add:

- Amadeus  
- Skyscanner  
- Kayak  
- Custom APIs  

…without touching the engine.

### **Why Rich for CLI polish?**
Because presentation matters.  
A polished CLI feels intentional and professional.

---

## 🛠️ **Future Enhancements**
- Add caching layer  
- Add DuckDB for local analytics  
- Add notifications (email/SMS)  
- Add multi‑airport scanning  
- Add weekend‑trip mode  
- Add mobile‑app API layer  
- Add “magic button” spontaneous travel engine  

---

## 📄 **License**
MIT License (or whichever you choose)

