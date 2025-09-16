import socket
from concurrent.futures import ThreadPoolExecutor, as_completed


class PortScanner():
    def __init__(self,target,ports):
        self.target = target
        self.ports = ports
    
    def scan_ports(self, port):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3)
        result =  s.connect_ex((self.target,port))
        s.close()
        if result == 0:
            return True
        else:
            return False

    
    def run_scan(self):
        print(f"Scanning {self.target}...")
        self.open_ports = []

        max_workers = 20

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_port = {executor.submit(self.scan_ports, port): port for port in self.ports}
           
            for fut in as_completed(future_to_port):
                port = future_to_port[fut]
                try:
                    is_open = fut.result()   
                except Exception as e:
                    print(f"Error scanning {port}: {e}")
                    continue

                if is_open:
                    print(f"Port {port} is OPEN")
                    self.open_ports.append(port)
                else:
                    print(f"Port {port} is CLOSED")

    
    def service_detection(self):
        port_dic = {
        20: "FTP Data",
        21: "FTP Control",
        22: "SSH",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        443: "HTTPS"
    }
        for port in self.open_ports:
            try:
               s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
               s.settimeout(3)
               s.connect((self.target,port))
               banner = s.recv(1024).decode().strip()
               s.close()
               if banner:
                   print(f"Port {port} is OPEN. Banner:{banner}")
               else:
                   print(f"Port is open|filtered. Banner:{port_dic.get(port,"Unknown service")}")
            except Exception as e:
                print(f"Error occured {e}")


test = '192.168.0.1'
ports = list(range(1,1001))
test_scan = PortScanner(test,ports)
test_scan.run_scan()