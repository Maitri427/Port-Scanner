# Python Port Scanner

A beginner-friendly TCP port scanner developed using Python.

## About the Project

This project is an educational cybersecurity tool inspired by the basic functionality of Nmap.

It allows users to enter an IPv4 address and select ports they want to scan using TCP connections.

## Features

- Scan a user-provided IPv4 address.
- Scan common ports.
- Scan a single port.
- Scan a custom port range.
- Scan selected individual ports.
- Scan all TCP ports (1–65535).
- Multithreaded scanning for improved performance.
- Displays port states and commonly associated service names.
- Handles invalid inputs and keyboard interruption.

## Technologies Used

- Python 3
- Socket Programming
- IP Address Validation (`ipaddress`)
- ThreadPoolExecutor
- Concurrent Futures (`concurrent.futures`)

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in your terminal.
4. Run:

```bash
python3 port_scanner.py
```

## Learning Objectives

This project helped me practise:

- Python functions and loops.
- TCP connections.
- IP address validation.
- Socket programming.
- Multithreading.
- Exception handling.

## Disclaimer

This project is created for educational purposes. Only scan systems and networks that you own or have explicit permission to test.
