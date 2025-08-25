import socket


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
        for port in self.ports:
            if self.scan_ports(port):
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


url = "youtube.com"
ports = [20,21,80,443]
yt = PortScanner(url,ports)
yt.run_scan()
yt.service_detection()