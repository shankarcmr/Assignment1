
# DevOps Python Challenges – Assignment Solutions

This repository contains solutions to a set of DevOps-focused Python exercises.
These tasks are designed to strengthen fundamentals in scripting, automation, monitoring, and configuration management.
You may solve **any 3 out of the 4 questions**.

---

## 📌 **Questions Overview**

### **Q1. Password Strength Checker**

In DevOps, security plays a critical role, and enforcing strong passwords is essential.
This task requires implementing a Python function `check_password_strength()` that validates passwords based on:

* Minimum length of **8 characters**
* Contains **uppercase and lowercase letters**
* Contains **at least one digit**
* Contains **at least one special character** (`! @ # $ %` etc.)

The script should:

* Take user input
* Validate it using the function
* Return a boolean result
* Provide user-friendly feedback (strong/weak password)

---

### **Q2. CPU Health Monitoring**

To ensure system stability, DevOps engineers often monitor server CPU usage.
This program continuously checks CPU utilization using the `psutil` library.

Requirements:

* Runs **indefinitely** until manually stopped
* Displays an alert if CPU usage exceeds a threshold (default: **80%**)
* Includes **error handling**
* Uses:

```python
psutil.cpu_percent()
```

**Expected Output Example:**

```
Monitoring CPU usage...
Alert! CPU usage exceeds threshold: 85%
Alert! CPU usage exceeds threshold: 90%
...
```

---

### **Q3. Configuration File Parser + JSON Save + GET API**

Configuration management automation is a key DevOps responsibility.

The task includes:

1. Read a configuration file (INI format)
2. Extract specific key-value pairs
3. Store them in a Python dictionary
4. Handle missing file or read errors gracefully
5. Save parsed data into a **JSON database file**
6. Build a simple **GET API endpoint** (using Flask) to fetch stored data

**Sample config file:**

```
[Database]
host = localhost
port = 3306
username = admin
password = secret

[Server]
address = 192.168.0.1
port = 8080
```

**Sample Output:**

```
Configuration File Parser Results:
Database:
- host: localhost
- port: 3306
- username: admin
- password: secret

Server:
- address: 192.168.0.1
- port: 8080
```

---

### **Q4. Backup Script – backup.py**

Backups are critical for resilience and disaster recovery.

Requirements:

* Script accepts **source directory** and **destination directory** as command-line arguments
* Copies all files from source → destination
* If a file already exists, append a **timestamp** to ensure uniqueness
* Handles errors (missing path, permission issues, etc.)

**Sample command:**

```bash
python backup.py /path/to/source /path/to/destination
```

Expected behavior:

* All files are copied
* Existing filenames are preserved with timestamp variants
* No crashes due to missing directories

---

## 📁 **Repository Structure (Suggested)**

```
├── Q1_password_strength/
│   └── password_checker.py
│
├── Q2_cpu_monitor/
│   └── cpu_monitor.py
│
├── Q3_config_parser/
│   ├── config.ini
│   ├── parser.py
│   └── app.py          # Flask GET request
│
├── Q4_backup_script/
│   └── backup.py
│
└── README.md
```

---

## 🚀 **How to Run the Scripts**

### **1. Clone the repository**

```bash
git clone https://github.com/yourusername/devops-python-challenges.git
cd devops-python-challenges
```

### **2. Install required dependencies**

```bash
pip install -r requirements.txt
```

---

## 🧪 **Running Individual Scripts**

### **Q1**

```bash
python Q1_password_strength/password_checker.py
```

### **Q2**

```bash
python Q2_cpu_monitor/cpu_monitor.py
```

### **Q3**

Run the parser:

```bash
python Q3_config_parser/parser.py
```

Run the API:

```bash
python Q3_config_parser/app.py
```

### **Q4**

```bash
python Q4_backup_script/backup.py <source> <destination>
```

---

## 📬 **Contributions**

Pull requests are welcome — feel free to improve, optimize, or restructure the code.

---

