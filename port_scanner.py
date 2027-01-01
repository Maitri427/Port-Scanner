import socket
import ipaddress
import errno
from concurrent.futures import ThreadPoolExecutor, as_completed


# ==========================================
#          PYTHON MINI NMAP
# ==========================================

def banner():

    print("""
    ==========================================
              PYTHON MINI NMAP
             NETWORK PORT SCANNER
    ==========================================
    """)


# ==========================================
#          TARGET VALIDATION
# ==========================================

def validate_target(target):

    try:

        ipaddress.IPv4Address(target)
        return True

    except ipaddress.AddressValueError:

        return False


# ==========================================
#          PORT SCANNING
# ==========================================

def scan_port(target, port):

    try:

        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as s:

            s.settimeout(1)

            result = s.connect_ex((target, port))

            if result == 0:
                return port, "OPEN"

            elif result == errno.ECONNREFUSED:
                return port, "CLOSED"

            else:
                return port, "NO RESPONSE/ERROR"

    except socket.timeout:

        return port, "NO RESPONSE"

    except OSError:

        return port, "ERROR"


# ==========================================
#          SCAN MULTIPLE PORTS
# ==========================================

def scan_ports(target, ports):

    print("\nStarting scan...")
    print("-" * 55)

    results = []

    # Process ports in batches to limit pending tasks.

    batch_size = 1000

    with ThreadPoolExecutor(max_workers=100) as executor:

        for i in range(0, len(ports), batch_size):

            batch = ports[i:i + batch_size]

            futures = [
                executor.submit(scan_port, target, port)
                for port in batch
            ]

            for future in as_completed(futures):

                results.append(future.result())

    results.sort()

    print("\nPORT       STATE          SERVICE")
    print("-" * 55)

    for port, status in results:

        try:

            service = socket.getservbyport(port, "tcp")

        except OSError:

            service = "Unknown"

        print(f"{port:<10} {status:<15} {service}")

    print("-" * 55)

    open_count = sum(
        1 for _, status in results
        if status == "OPEN"
    )

    closed_count = sum(
        1 for _, status in results
        if status == "CLOSED"
    )

    print(f"Target IP: {target}")
    print(f"Total ports scanned: {len(results)}")
    print(f"Open ports found: {open_count}")
    print(f"Closed ports found: {closed_count}")

    print("\nScan completed!")


# ==========================================
#          PORT SELECTION
# ==========================================

def choose_ports():

    while True:

        print("""
        ==========================================
                  SELECT SCAN TYPE
        ==========================================

        1. Scan common ports
        2. Scan a specific port
        3. Scan custom port range
        4. Scan selected ports
        5. Scan all ports (1-65535)

        """)

        choice = input("Enter your choice: ").strip()

        # OPTION 1: COMMON PORTS

        if choice == "1":

            return [
                20, 21, 22, 23, 25, 53, 80,
                110, 139, 143, 443, 445, 3306,
                3389, 5432, 8080, 8443
            ]

        # OPTION 2: SINGLE PORT

        elif choice == "2":

            try:

                port = int(input("Enter port number: "))

                if 1 <= port <= 65535:

                    return [port]

                print("Port must be between 1 and 65535.")

            except ValueError:

                print("Invalid input! Enter a number.")

        # OPTION 3: CUSTOM PORT RANGE

        elif choice == "3":

            try:

                start = int(input("Enter starting port: "))
                end = int(input("Enter ending port: "))

                if 1 <= start <= end <= 65535:

                    return list(range(start, end + 1))

                print("Invalid port range!")

            except ValueError:

                print("Invalid input! Enter numbers only.")

        # OPTION 4: SELECTED PORTS

        elif choice == "4":

            try:

                values = input(
                    "Enter ports separated by commas: "
                )

                ports = [
                    int(p.strip())
                    for p in values.split(",")
                ]

                if not ports:

                    print("No ports entered.")

                elif all(1 <= p <= 65535 for p in ports):

                    return sorted(set(ports))

                else:

                    print("Ports must be between 1 and 65535.")

            except ValueError:

                print("Invalid input! Enter numbers separated by commas.")

        # OPTION 5: ALL PORTS

        elif choice == "5":

            confirm = input(
                "Scan all 65535 TCP ports? (yes/no): "
            ).strip().lower()

            if confirm == "yes":

                return list(range(1, 65536))

            print("Full port scan cancelled.")

        else:

            print("Invalid choice! Select between 1 and 5.")

        print("\nPlease try again.")


# ==========================================
#          MAIN FUNCTION
# ==========================================

def main():

    banner()

    target = input("Enter target IPv4 address: ").strip()

    if not validate_target(target):

        print("Invalid IPv4 address!")
        return

    print(f"\nTarget: {target}")

    ports = choose_ports()

    print(f"\nSelected ports: {len(ports)}")

    scan_ports(target, ports)


# ==========================================
#          PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\n\nScan interrupted by user.")