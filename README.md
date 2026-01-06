

# 📘 OPC UA Client Data Logger (FreeOpcUa)

## 📌 Project Overview

This project implements an **OPC UA Client** using **Python** that connects to a **simulated OPC UA Server**, reads **10 dummy tags at regular intervals**, and logs the data into **hourly CSV files** with accurate timestamps.

The solution uses **FreeOpcUa** to avoid paid simulators and email restrictions, making it lightweight and easy to run locally.

---

## 🎯 Objectives

* Simulate an OPC UA server with dummy tags
* Develop a Python OPC UA client
* Read 10 tags **once per minute**
* Log data into **hourly CSV files**
* Ensure accurate timestamps (Human-readable + Epoch UTC)
* Run continuously without manual intervention

---

## 🧰 Tech Stack

* **Programming Language:** Python 3.10+
* **OPC UA Library:** freeopcua
* **Data Handling:** pandas
* **OS:** Windows / Linux

---

## 📂 Project Structure

```
opcua-client-logger/
│
├── opcua_server.py      # OPC UA Server with 10 dummy tags
├── opcua_client.py      # OPC UA Client & data logger
├── logs/                # Hourly CSV log files
│   ├── OPC_Log_YYYY-MM-DD_HH.csv
│
├── README.md
```

---

## 🔧 Prerequisites

Make sure Python is installed:

```bash
python --version
```

Install required libraries:

```bash
pip install freeopcua pandas
```

---

## ▶️ How to Run the Project

### 🔹 Step 1: Start OPC UA Server

Open **Terminal 1** and run:

```bash
python opcua_server.py
```

Expected output:

```
Namespace index = X
OPC UA Server started at opc.tcp://localhost:4840
```

⚠️ Keep this terminal running.

---

### 🔹 Step 2: Start OPC UA Client

Open **Terminal 2** and run:

```bash
python opcua_client.py
```

Expected output:

```
Connected to OPC UA Server
DummyTags and Tag nodes discovered
Logged: {...}
```

---

## 📊 Output Details

### 📁 CSV File Naming Format

```
OPC_Log_YYYY-MM-DD_HH.csv
```

### 📄 CSV Columns

| Column Name | Description      |
| ----------- | ---------------- |
| Timestamp   | 24-hour datetime |
| Epoch       | UTC epoch time   |
| Tag1–Tag10  | Dummy tag values |

### 📄 Sample Data

```
Timestamp,Epoch,Tag1,Tag2,Tag3,Tag4,Tag5,Tag6,Tag7,Tag8,Tag9,Tag10
2026-01-07 00:01:00,1767724860,12,45,67,23,89,34,56,78,90,11
```

---

## ⚙️ Automation Features

* Runs continuously
* Automatically switches CSV file on hour change
* Dynamic node discovery (no hardcoded NodeIds)
* Accurate UTC timestamping

---

## 🧠 Key Learning Outcomes

* Understanding OPC UA client-server architecture
* Handling namespace and NodeId challenges
* Dynamic node browsing in OPC UA
* Industrial-style data logging automation

---


## 🚀 Future Enhancements

* Excel (.xlsx) output support
* Auto reconnect on server failure
* Config file for endpoints and intervals
* GUI or CLI-based configuration

---

## 👤 Author

**Sudeep Solapure**
*Data Integration Internship Applicant*

---

## 🔗 GitHub Repository

```
https://github.com/your-username/opcua-client-logger
```

---


Just tell me 👍
