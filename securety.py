import socket
import requests
import uuid
import subprocess
import platform

class SystemInfo:


    def get_local_IP(self):
        
        try:
            
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
            return local_ip
        except Exception as e:
            return f"Error getting local IP: {e}"

    def get_public_IP(self):
        
        try:
            
            response = requests.get('https://api.ipify.org')
            if response.status_code == 200:
                return response.text
            else:
                return f"Could not get public IP. Status code: {response.status_code}"
        except requests.exceptions.RequestException as e:
            return f"Error getting public IP: {e}"

    def get_mac_address(self):
       
        mac = ':'.join(['{:02x}'.format((uuid.getnode() >> elements) & 0xff) 
                        for elements in range(0,2*6,2)][::-1])
        return mac.upper()

    def get_wifi_password(self):
        
        system = platform.system()
        try:
            if system == "Windows":
                
                return "On Windows, this requires running 'netsh wlan show profile name=\"SSID\" key=clear' as Admin."
            
            elif system in ["Linux", "Darwin"]: # Linux or macOS
                return f"Password retrieval on {system} is complex and highly restricted. Requires root/sudo access and specific file/command parsing."
            else:
                return f"Automated password retrieval is not supported or is too system-specific for {system}."

        except Exception as e:
            return f"Error retrieving Wi-Fi password: {e}"


system_info_collector = SystemInfo()

print("="*40)
print("System Information Collector Results")
print("="*40)

print(f"Local IP Address:\t{system_info_collector.get_local_IP()}")
print(f"Public IP Address:\t{system_info_collector.get_public_IP()}")
print(f"MAC Address:\t\t{system_info_collector.get_mac_address()}")
print(f"Wi-Fi Password:\t\t{system_info_collector.get_wifi_password()}")

print("="*40)