from netmiko import ConnectHandler

# Replace these with your actual credentials
CURRENT_ADMIN_PASS = "Ahmed@1234567" 

device = {
    'device_type': 'fortinet',
    'host': '10.10.10.8',
    'username': 'admin',
    'password': CURRENT_ADMIN_PASS,
}

# The sequence of commands to create a local VPN/Firewall user

commands = [
    'config firewall policy',
    'edit 0',
    'set name "Internal_to_Internet"',
    'set srcintf "any"',
    'set dstintf "any"',
    'set srcaddr "all"',
    'set dstaddr "all"',
    'set action accept',
    'set schedule "always"',
    'set service "ALL"',
    'set nat enable',
    'next',
    'end'
]

try:
    with ConnectHandler(**device) as net_connect:
        # Use cmd_verify=False so Netmiko doesn't wait for a prompt 
        # after sending the password (which doesn't echo back)
        output = net_connect.send_config_set(commands, cmd_verify=False)
        print("Configuration Result:")
        print(output)
except Exception as e:
    print(f"Connection failed: {e}")
