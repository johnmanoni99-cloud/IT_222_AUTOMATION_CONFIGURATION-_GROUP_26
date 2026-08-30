# 🏥 Regional Hospital Department Network

> A comprehensive GNS3-based network simulation for healthcare IT infrastructure with automated configuration, testing, and verification capabilities.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Project Topology](#project-topology)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Project Structure](#project-structure)
- [Usage Guide](#usage-guide)
- [Workflow & Best Practices](#workflow--best-practices)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

This project is a production-grade **GNS3-based network simulation** designed for a hospital department environment. It leverages **Python automation** with **Netmiko** to configure, test, and verify Cisco IOS routers and switches in a fully simulated lab environment.

The automation framework eliminates manual CLI commands, reduces configuration errors, and provides repeatable, verifiable network deployments—ideal for healthcare environments where reliability is critical.

### 🎓 Learning Outcomes

- Network device configuration automation
- VLAN design and switch management
- Inter-departmental routing strategies
- Network connectivity validation
- IOS CLI automation with Python
- Infrastructure as Code (IaC) principles

---

## 📡 Project Topology

```
┌─────────────────────────────────────────────────────┐
│           REGIONAL HOSPITAL NETWORK                 │
├─────────────────────────────────────────────────────┤
│                                                     │
│   ┌──────────────┐          ┌──────────────┐      │
│   │   ACADEMIC   │          │   ACADEMIC   │      │
│   │   (Left)     │          │   (Right)    │      │
│   └──────┬───────┘          └───────┬──────┘      │
│          │                          │             │
│     ┌────▼─────┐            ┌──────▼────┐        │
│     │    R1    │◄──────────►│    R2     │        │
│     │ (Router) │   (Links)  │ (Router)  │        │
│     └────┬─────┘            └──────┬────┘        │
│          │                         │              │
│     ┌────▼─────┐            ┌──────▼────┐        │
│     │   SW1    │            │    SW2    │        │
│     │(Switch)  │            │ (Switch)  │        │
│     └┬───┬─────┘            └──────┬┬───┘        │
│      │   │                         ││            │
│  ┌───▼┐ ┌▼───┐   LABORATORY   ┌───▼▼──┐ ┌────┐ │
│  │PC1 │ │PC2 │                │ PC3   │ │PC4 │ │
│  └────┘ └────┘                └───────┘ └────┘ │
│                                                     │
└─────────────────────────────────────────────────────┘
```

**Key Components:**
- **Routers:** R1, R2 (inter-departmental connectivity)
- **Switches:** SW1, SW2 (VLAN management & access layer)
- **End Devices:** PC1, PC2, PC3, PC4 (user access points)
- **Connectivity Zones:** Academic (left/right departments) & Laboratory

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🤖 **Automated Configuration** | Push router and switch configs via Python scripts |
| ✅ **Connectivity Testing** | Auto-run ping and traceroute across all links |
| 🔍 **Network Verification** | Validate running configs with `show` commands |
| 📊 **Template-Based Configs** | Reusable templates for scalability |
| 📝 **Modular Scripts** | Separate scripts per device for flexibility |
| 🔐 **Secure Credentials** | Support for username/password/enable secret |
| 📈 **Production-Ready** | Suitable for real healthcare lab environments |

---

## 📦 Prerequisites

### Required Software
- **GNS3** (latest version recommended)
  - [Download GNS3](https://www.gns3.com/software/download)
- **Python 3.8+**
  - [Python.org](https://www.python.org/downloads/)
- **Cisco IOS Images** (loaded in GNS3)
  - Router images (e.g., c3600, c7200)
  - Switch images (e.g., c2950, c3550)

### Python Dependencies

```bash
# Install Netmiko for device connectivity
pip install netmiko

# Optional: for enhanced logging and debugging
pip install colorlog

# Optional: for YAML config files (if using templates)
pip install pyyaml
```

---

## 🚀 Installation & Setup

### Step 1: Clone/Download the Project

```bash
# If using git
git clone <repository-url> regional-hospital-network
cd regional-hospital-network

# Or manually download and extract the project folder
```

### Step 2: Load GNS3 Topology

1. Open **GNS3**
2. Click **File → Open Project**
3. Navigate to and select: `Regional Hospital Departiment.gns3`
4. Wait for the topology to load completely

### Step 3: Start Network Devices

1. Select all devices (Ctrl+A) or individually select R1, R2, SW1, SW2
2. Right-click → **Start** (or use the Start button in toolbar)
3. Wait for all devices to show **Running** status (green indicator)

### Step 4: Configure Connection Parameters

Each Python script contains connection settings at the top. Update these for your GNS3 environment:

**Example (edit each `*_config.py` file):**

```python
# Connection settings
DEVICES = {
    'r1': {
        'host': '127.0.0.1',      # GNS3 Server IP (localhost or VM IP)
        'port': 5000,              # Console port (visible in GNS3)
        'username': 'admin',       # Device username (if required)
        'password': 'cisco123',    # Device password
        'secret': 'cisco456',      # Enable password (if required)
        'device_type': 'cisco_ios',
    },
    # ... other devices
}
```

**Finding Console Ports in GNS3:**
- Right-click any device → **Console** (check the port number)
- Or hover over device connections to see port numbers

### Step 5: Verify Connectivity

Test basic connectivity before running full automation:

```bash
# From Python, test a single connection
python -c "from netmiko import ConnectHandler; conn = ConnectHandler(...)"
```

---

## 📂 Project Structure

```
Regional Hospital Department/
├── README.md                              # This file
├── Regional Hospital Departiment.gns3    # GNS3 topology file
│
├── 📂 ROUTER CONFIGURATION
├── r1_config.py                          # R1 base configuration
├── r2_config.py                          # R2 base configuration
├── router_config_template.py             # Reusable router template
│
├── 📂 SWITCH CONFIGURATION
├── sw1_config.py                         # SW1 VLAN & port config
├── sw2_config.py                         # SW2 VLAN & port config
│
├── 📂 TESTING & VERIFICATION
├── r1_test.py                            # R1 connectivity tests
├── r2_test.py                            # R2 connectivity tests
├── sw1_test.py                           # SW1 functionality tests
├── sw2_test.py                           # SW2 functionality tests
├── router_test_template.py               # Reusable test template
│
├── 📂 NETWORK VALIDATION
├── r1_verify.py                          # Verify R1 running config
├── r2_verify.py                          # Verify R2 running config
├── sw1_verify.py                         # Verify SW1 config
├── sw2_verify.py                         # Verify SW2 config
├── router_verify_template.py             # Reusable verify template
│
├── 📂 NETWORK-WIDE AUTOMATION
├── network_test(1).py                    # Full network connectivity test
├── network_verify(1).py                  # Full network validation
├── network_test_template(1).py           # Reusable end-to-end template
├── network_verify_template(1).py         # Reusable validation template
│
└── project-files/                        # GNS3 project internal files
    └── ...
```

---

## 💡 Usage Guide

### 🔧 Configure Devices

Apply initial configuration to all devices:

```bash
# Configure routers
python r1_config.py
python r2_config.py

# Configure switches
python sw1_config.py
python sw2_config.py

# Expected output: "Successfully configured device R1", etc.
```

### ✅ Test Connectivity

Verify network paths and device reachability:

```bash
# Test individual routers
python r1_test.py
python r2_test.py

# Run full network connectivity test
python network_test(1).py

# Expected output: Ping results and traceroute information
```

### 🔍 Verify Network State

Inspect active configurations and interface status:

```bash
# Verify router configurations
python r1_verify.py
python r2_verify.py

# Verify switch VLAN and port status
python sw1_verify.py
python sw2_verify.py

# Full network verification
python network_verify(1).py

# Expected output: show command results (running-config, interfaces, routing tables)
```

---

## 🔄 Workflow & Best Practices

### 📋 Recommended Workflow

```
1. PREPARE
   ├─ Load GNS3 topology
   ├─ Start all devices
   └─ Update connection parameters in scripts

2. CONFIGURE
   ├─ Run device config scripts (r1_config.py, sw1_config.py, etc.)
   ├─ Verify devices accepted configuration
   └─ Wait for all config tasks to complete

3. TEST
   ├─ Run individual device tests
   ├─ Run network-wide connectivity tests
   └─ Verify all links are passing traffic

4. VERIFY
   ├─ Run device verification scripts
   ├─ Inspect running configurations
   ├─ Check interface status and routing tables
   └─ Validate network behavior meets requirements

5. DOCUMENT
   ├─ Export final configs from GNS3
   ├─ Archive successful automation runs
   └─ Note any manual interventions needed
```

### ⚙️ Using Templates

For larger deployments or modifications:

1. **Edit the template file:**
   ```bash
   nano router_config_template.py
   # Modify commands, add new config blocks
   ```

2. **Generate device-specific script:**
   ```bash
   python router_config_template.py > r3_config.py
   ```

3. **Customize and deploy:**
   ```bash
   python r3_config.py
   ```

### 🔐 Security Notes

- 🚨 **Never commit credentials to git** — use environment variables:
  ```python
  import os
  username = os.getenv('DEVICE_USER', 'admin')
  password = os.getenv('DEVICE_PASS', 'cisco123')
  ```

- Use SSH where possible (requires IOS image support)
- Keep console access behind firewall
- Rotate credentials regularly in production labs

---

## 🐛 Troubleshooting

### Issue: "Connection refused" when running scripts

**Solution:**
```bash
# 1. Verify devices are running in GNS3 (green status)
# 2. Confirm GNS3 server IP (usually 127.0.0.1 for local)
# 3. Double-check console port numbers:
#    - Right-click device in GNS3 → Console
#    - Update port in script
# 4. Test with telnet:
telnet 127.0.0.1 5000  # Replace with actual port
```

### Issue: "Authentication failed" error

**Solution:**
```python
# Update credentials in script:
DEVICES = {
    'device': {
        'username': 'admin',      # Default is often blank
        'password': '',           # Try empty password
        'secret': '',             # Try empty enable password
    }
}
```

### Issue: Script hangs/timeout

**Solution:**
```python
# Increase timeout in Netmiko calls:
from netmiko import ConnectHandler

ssh = ConnectHandler(
    device_type='cisco_ios',
    host='127.0.0.1',
    username='admin',
    password='cisco',
    conn_timeout=30,  # Increase from default 10
    read_timeout=60,
)
```

### Issue: GNS3 console ports change after restart

**Solution:**
- Ports are assigned dynamically; always verify after GNS3 restart
- Use GNS3 UI to confirm port assignments before running scripts
- Consider using device hostname + credential-based lookup if available

---

## 📝 Tips & Tricks

| Tip | Benefit |
|-----|---------|
| Use `screen` or `tmux` to run scripts in background | Monitor execution without blocking terminal |
| Add logging to scripts | Track automation runs for auditing |
| Version control configs separately | Easy rollback if needed |
| Test on isolated lab first | Validate scripts before production |
| Use `config replace` commands carefully | Atomic config updates reduce downtime |

---

## 🤝 Contributing

Have improvements? We welcome contributions!

1. Create a new branch: `git checkout -b feature/my-improvement`
2. Make your changes and test thoroughly
3. Commit with clear messages: `git commit -am "Add hospital dept automation"`
4. Push to your fork: `git push origin feature/my-improvement`
5. Open a Pull Request with detailed description

---

## 📄 License

This project is provided as-is for educational and lab purposes.

---

## 📞 Support & Questions

- **GNS3 Help:** https://docs.gns3.com/
- **Netmiko Documentation:** https://github.com/ktbyers/netmiko
- **Cisco IOS CLI:** https://www.cisco.com/

---

## 🎉 Quick Start Checklist

- [ ] GNS3 installed and running
- [ ] Cisco IOS images available in GNS3
- [ ] Python 3.8+ installed
- [ ] `pip install netmiko` completed
- [ ] Project topology loaded in GNS3
- [ ] All devices showing "Running" status
- [ ] Console ports mapped in scripts
- [ ] Credentials configured
- [ ] Run `python network_test(1).py` and verify output ✅

---

**Last Updated:** August 2026  
**Maintained By:** Hospital IT Automation Team  
**Status:** ✅ Production-Ready
# IT_222_AUTOMATION_CONFIGURATION-_GROUP_26
#   I T _ 2 2 2 _ A U T O M A T I O N _ C O N F I G U R A T I O N - _ G R O U P _ 2 6  
 #   I T _ 2 2 2 _ A U T O M A T I O N _ C O N F I G U R A T I O N - _ G R O U P _ 2 6  
 