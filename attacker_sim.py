import time
import random

print("🔴 Starting Threat Simulator... Press Ctrl+C to stop.\n")

# Loop selama-lamanya untuk sentiasa hantar attack palsu
while True:
    # 1. Generate IP Address palsu secara random
    ip1 = random.randint(1, 255)
    ip2 = random.randint(0, 255)
    ip3 = random.randint(0, 255)
    ip4 = random.randint(1, 255)
    random_ip = f"{ip1}.{ip2}.{ip3}.{ip4}"
    
    # 2. AYAT LOG SEBENAR (Ini yang paling penting untuk analyzer baca!)
    fake_log = f"Mar 14 12:00:01 server sshd[1234]: Failed password for invalid user admin from {random_ip} port 22 ssh2\n"
    
    # 3. Masukkan ayat tu ke dalam file sample.log
    with open('sample.log', 'a') as log_file:
        log_file.write(fake_log)
        
    # 4. Print kat terminal simulator supaya kau nampak dia tengah buat kerja
    print(f"🔴 Injected fake attack line from IP: {random_ip}")
    
    # 5. Berhenti sekejap (1 saat) sebelum tembak IP seterusnya
    time.sleep(1)