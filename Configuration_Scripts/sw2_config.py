from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

# Start SW1 in GNS3 before running this script.
# Enter the GNS3 VM/server IP address and the TELNET
# console port assigned to SW1.
switch = {
    "device_type": "cisco_ios_telnet",
    "host": "192.168.196.128",
    "username": "",
    "password": "",
    "secret": "",
    "port": 5000,
}


# Enter the Cisco IOS commands required to configure SW1
# according to the provided network.
commands = [

         "hostname SW2",
    "interface GigabitEthernet0/2",
    "no shutdown",
    "interface GigabitEthernet0/1",
    "no shutdown"
]

connection = None

try:
    # Connect to SW1 through its GNS3 TELNET console.
    connection = ConnectHandler(**switch)

    # Enter privileged EXEC mode if an enable password is configured.
    if switch["secret"]:
        connection.enable()

    # Send the configuration commands to SW1.
    output = connection.send_config_set(commands)
    print(output)

    # Save the SW1 configuration.
    connection.save_config()

    print("\nSW1 configuration completed successfully.")


except NetmikoTimeoutException:
    print(
        "Connection timed out. Check the GNS3 VM IP address, "
        "SW1 TELNET console port, GNS3 VM, and switch state."
    )


except NetmikoAuthenticationException:
    print(
        "Authentication failed. Check the username, password, "
        "and enable password."
    )


except Exception as error:
    print(f"Unexpected error: {error}")


finally:
    # Close the TELNET session.
    if connection is not None:
        connection.disconnect()