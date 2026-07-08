import time
import re

print("🛡️ Starting Live Security Monitor... Press Ctrl+C to stop.")

# Regex pattern to match an IP address (e.g., 192.168.1.1)
ip_pattern = r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}'

# Open sample.log in append/read mode ('a+'). If it doesn't exist, Python creates it.
with open('sample.log', 'a+') as log_file:
    
    # CRITICAL: Move the reading cursor to the very end of the file.
    # This ensures it only processes NEW log lines written AFTER the script starts.
    log_file.seek(0, 2) 
    
    while True:
        line = log_file.readline()
        
        # If there is no new line, pause for 1 second and check again
        if not line:
            time.sleep(1)
            continue
            
        # If a line appears, check if it's a failed login attempt
        if "Failed password" in line:
            
            # Search the log line for an IP address matching our Regex pattern
            match = re.search(ip_pattern, line)
            
            if match:
                bad_ip = match.group() # Extract the raw IP address string
                print(f"🚨 ALERT! Brute-force attack detected from IP: {bad_ip}")
                
                # Instantly save this malicious IP to our blocklist file
                with open('blocklist.txt', 'a') as block_file:
                    block_file.write(bad_ip + '\n')