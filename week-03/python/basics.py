# data types
name = "Hamza"
age = 22
ratio = 3.5
is_intern = True
ports = [22, 80, 443]
server = {"host": "ubuntu-vm", "port": 22}
unique = {1, 2, 2, 3}
print(type(name), type(age), type(ratio), type(is_intern))
print(ports, server, unique)

# function
def is_open(port, open_ports):
    return port in open_ports

print(is_open(22, ports))
print(is_open(8080, ports))

# loop
for p in ports:
    print("Port:", p)
