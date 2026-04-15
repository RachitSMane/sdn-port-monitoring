# SDN-Based Port Status Monitoring Tool

##  Problem Statement

Traditional networks lack centralized monitoring, making it difficult to detect port failures in real time.

##  Objective

To build an SDN-based system that detects, logs, and displays switch port status (UP/DOWN) in real time.

---

##  Concept

This project uses Software Defined Networking (SDN) where:

* Control plane is centralized
* Data plane (switch) is controlled by POX
* Communication happens using OpenFlow

---

##  Technologies Used

* Mininet
* POX Controller
* Python
* OpenFlow Protocol

---

##  Network Topology

* 1 Switch (s1)
* 3 Hosts (h1, h2, h3)

---

##  How to Run

### Step 1: Start Controller

```
cd ~/pox
./pox.py log.level --DEBUG misc.port_monitor forwarding.l2_learning
```

### Step 2: Start Mininet

```
sudo mn --topo single,3 --controller=remote
```

---

##  Testing

### Check Connectivity

```
pingall
```

### Simulate Failure

```
link s1 h1 down
```

### Recovery

```
link s1 h1 up
```

---

##  Sample Output

```
[2026-04-15 22:41:10] WARNING: PORT 1 is DOWN
[2026-04-15 22:41:13] PORT 1 is UP
```

---

##  Log File

Logs are stored at:

```
/home/rachit/port_monitor_log.txt
```

---

##  Features

* Real-time monitoring
* Timestamp logging
* Alert generation
* File-based logging

---

##  Screenshots

(Add screenshots of pingall, port down, port up, logs)

---

##  Conclusion

This project demonstrates how SDN enables centralized monitoring and real-time fault detection.

---
