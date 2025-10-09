port_details = {
    '22': 'ssh',
    '21': 'ftp',
    '23': 'telnet',
    '80': 'http',
    '443': 'https',
    '53' : 'DNS'
}

print("====== Port Details ======")
for port in port_details:

    print("{} -> {}".format(port, port_details[port]))
