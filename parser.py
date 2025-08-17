import re

# Open the file in read mode
with open("demo.txt", "r") as log_data:
    content = log_data.read()  # Read the entire file content

# Define the IPv4 regex pattern
ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'

# Find all IP addresses in the content
ip_addresses = re.findall(ip_pattern, content)

# Print the extracted IPs
print("Extracted IP addresses:") 
with open("ip.txt","w") as outputfile:
    for ip in set(ip_addresses):
        outputfile.write(ip+"\n")

    


