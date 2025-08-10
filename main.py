import ipaddress
import time
from common_ports import COMMON_PORTS  

def port_scan_common(ip):
    from custom_scan import port_scan_multi  
    print("Scanning common ports...")
    start_time = time.time()  # Tarama başlangıç zamanı
    port_scan_multi(ip, COMMON_PORTS)
    end_time = time.time()  # Tarama bitiş zamanı
    print(f"Common ports scan completed in {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    scan_type = input("Enter scan type (custom/common): ").strip().lower()
    ip_input = input("Enter IP address to scan: ")
    try:
        ip = ipaddress.ip_address(ip_input)
        if ip.version == 4:
            if scan_type == 'custom':
                port_input = input("Enter port numbers to scan (comma separated): ")
                port_list = [int(port.strip()) for port in port_input.split(",")]
                from custom_scan import port_scan_multi  
                start_time = time.time()  # Tarama başlangıç zamanı
                port_scan_multi(ip_input, port_list)
                end_time = time.time()  # Tarama bitiş zamanı
                print(f"Custom ports scan completed in {end_time - start_time:.2f} seconds")
                
            elif scan_type == 'common':
                port_scan_common(ip_input)
                
            else:
                print("Invalid scan type. Please choose 'custom' or 'common'.")
                
        else:
            print("Invalid IP address format. Please enter a valid IPv4 address.")
    except ValueError:
        print("Invalid IP address format or port number. Please enter valid IPv4 address and port numbers.")




