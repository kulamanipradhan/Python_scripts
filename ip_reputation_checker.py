#this is just a script for practicing with mock data 
#Also the IP.txt is mock data 

import csv
import random 
def get_Threat_label(score):
    if score < 30:
        return random.choice(["Malware","Botnet","Spam","Phishing"])
    elif score<70:
        return random.choice(["Proxy","VPN","Suspicious"])
    else:
        return "clean"

with open("ip.txt","r") as IP_file:
    ip_list = [line.strip() for line in IP_file.readlines()]
#print(ip_list)

reputation_data =[]
for ip in ip_list:
    score = random.randint(0,100)
    label = get_Threat_label(score)
    reputation_data.append({
        "IP Address": ip,
        "Reputation Score": score,
        "Threat Label": label
})

#print(reputation_data)


with open("ip_reputation_report.csv", "w", newline="") as csvfile:
    fieldnames = ["IP Address", "Reputation Score", "Threat Label"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for entry in reputation_data:
        writer.writerow(entry)
print("Your ip_reputation_report generated in csv format")




