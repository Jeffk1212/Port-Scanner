import socket

class PortScanner():
    def __init__(self, target, ports):
        """
        Initialize the scanner with a target host and a list of ports to scan.
        
        Args:
            target (str): Hostname or IP address to scan.
            ports (list): List of port numbers to scan.
        """
        self.target = target
        self.ports = ports
    
    def scan_ports(self, port):
        """
        Attempts to connect to a given port on the target.
        
        Args:
            port (int): Port number to scan.
        
        Returns:
            bool: True if the port is open, False otherwise.
        """
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Create TCP socket
        s.settimeout(3)  # Timeout so program doesn’t hang forever
        result = s.connect_ex((self.target, port))  # Try to connect (returns 0 if successful)
        s.close()
        return result == 0

    def run_scan(self):
        """
        Iterates through the list of ports and checks if they are open or closed.
        Saves open ports for later service detection.
        """
        print(f"Scanning {self.target}...")
        self.open_ports = []  # Keep track of open ports
        for port in self.ports:
            if self.scan_ports(port):
                print(f"Port {port} is OPEN")
                self.open_ports.append(port)
            else:
                print(f"Port {port} is CLOSED")
    
    def service_detection(self):
        """
        Attempts basic service detection:
        - Uses a dictionary of well-known ports.
        - Tries to grab banners from open ports (if the service responds).
        """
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
                s.connect((self.target, port))
                banner = s.recv(1024).decode().strip()  # Attempt to read service banner
                s.close()
                
                if banner:
                    print(f"Port {port} is OPEN. Banner: {banner}")
                else:
                    # If no banner, fall back to known service dictionary
                    print(f"Port {port} is open|filtered. Service: {port_dic.get(port, 'Unknown service')}")
            except Exception as e:
                print(f"Error occurred on port {port}: {e}")


# Example usage
url = "youtube.com"
ports = [20, 21, 80, 443]

yt = PortScanner(url, ports)
yt.run_scan()
yt.service_detection()
