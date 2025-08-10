import socket
import time

def port_scan(ip, port):
    start_time = time.time()
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip, port))
        end_time = time.time()
        duration = end_time - start_time

        try:
            service_name = socket.getservbyport(port)
        except OSError:
            service_name = "Unknown service"
        
        if result == 0:  
            return True, port, service_name, duration  
        
        sock.close()
    except socket.error as e:
        end_time = time.time()
        duration = end_time - start_time
        print(f"Error: {e} (Time taken: {duration:.4f} seconds)")
    return False, None, None, None  

def port_scan_multi(ip, port_list):
    open_ports = []
    for port in port_list:
        if 0 < port <= 65535:
            is_open, port_num, service_name, duration = port_scan(ip, port)
            if is_open:
                open_ports.append((port_num, service_name, duration))
        else:
            print(f"Port number {port} is not valid, skipping.")
    
    if open_ports:
        print(f"Total open ports found: {len(open_ports)}")
        for port_num, service_name, duration in open_ports:
            print(f"Port {port_num} ({service_name}) is open (Time taken: {duration:.4f} seconds)")
    else:
        print("No open ports found.")
