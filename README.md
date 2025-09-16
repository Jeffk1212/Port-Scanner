# 🔎 Python Port Scanner

A Python-based port scanner that can detect open ports and perform basic service detection.
This project demonstrates networking concepts, concurrency with threading, and performance measurement.

---

## ✨ Features

* Scan multiple ports on a specified target.
* Detect whether ports are **open** or **closed**.
* Basic service detection for common ports (FTP, SSH, HTTP, HTTPS, etc.).
* Banner grabbing (attempts to capture service data from open ports).
* **Threaded scanning** with `ThreadPoolExecutor` for faster execution.
* Measure and compare sequential vs threaded scan times to show performance improvement.

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/Jeffk1212/Port-Scanner.git
cd Port-Scanner
```


## ⚡ Usage

Run the scanner on a target host:

```bash
python portscanner.py
```

