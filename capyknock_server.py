# capyknock server
#
#   The pyknock server process SPA packets and open firewall rules
#   once the authorization is successful.
#
#   Periodically firewall is cleanup from older allowed IPs.

banner = {}
banner["asciiart_welcome_banner"]=r"""
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣞⣆⢀⣠⢶⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⢀⣀⡤⠤⠖⠒⠋⠉⣉⠉⠹⢫⠾⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢠⡏⢰⡴⠀⠀⠀⠉⠙⠟⠃⠀⠀⠀⠈⠙⠦⣄⡀⢀⣀⣠⡤⠤⠶⠒⠒⢿⠋⠈⠀⣒⡒⠲⠤⣄⡀⠀⠀⠀⠀⠀⠀
⢸⠀⢸⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠀⠴⠂⣀⠀⠀⣴⡄⠉⢷⡄⠚⠀⢤⣒⠦⠉⠳⣄⡀⠀⠀⠀
⠸⡄⠼⠦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣄⡂⠠⣀⠐⠍⠂⠙⣆⠀⠀
⠀⠙⠦⢄⣀⣀⣀⣀⡀⠀⢷⠀⢦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠰⡇⠠⣀⠱⠘⣧⠀
⠀⠀⠀⠀⠀⠀⠀⠈⠉⢷⣧⡄⢼⠀⢀  capyknock-server ⠀ ⠈⠀⡈⠀⢄⢸⡄
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⣿⡀⠃⠘⠂⠲⡀⠀⠀⠀         ⠀⠀    ⠀ ⠙⠀⡈⢘⡇
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢫⡑⠣⠰⠀⢁⢀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⠀⠁⣸⠁
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⣯⠂⡀⢨⠀⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡆⣾⡄⠀⠀⠀⠀⣀⠐⠁⡴⠁⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣧⡈⡀⢠⣧⣤⣀⣀⡀⢀⡀⠀⠀⢀⣼⣀⠉⡟⠀⢀⡀⠘⢓⣤⡞⠁⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢺⡁⢁⣸⡏⠀⠀⠀⠀⠁⠀⠉⠉⠁⠹⡟⢢⢱⠀⢸⣷⠶⠻⡇⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢈⡏⠈⡟⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠑⢄⠁⠀⠻⣧⠀⠀⣹⠁⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⡤⠚⠃⣰⣥⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⠼⢙⡷⡻⠀⡼⠁⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠟⠿⡿⠕⠊⠉⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣶⣾⠉⣹⣷⣟⣚⣁⡼⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠙⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""
banner["welcome_banner"]=""

asciiart = True
def printbanner(pbanner):
    global banner
    if(asciiart):
        print(banner["asciiart_"+pbanner])
    else:
        print(banner[pbanner])


from scapy.sendrecv import AsyncSniffer
from scapy.layers.inet import IP, UDP
from scapy.config import conf
from cryptography.fernet import Fernet
from collections import deque
from datetime import datetime
from queue import Queue, Empty
import json
import socket
import time
import pyotp
import logging
import ipaddress
from logging.handlers import TimedRotatingFileHandler
from capyknock_winfirewall import *

# Global Variables
incoming_IP                 = ""
incoming_JSON               = ""
incoming_IP_JSON_queue      = Queue(maxsize=100)
incoming_IP_queue           = ""
incoming_JSON_queue         = ""
current_time                = ""
otp_queue                   = deque(maxlen=1000)
bannedip_queue              = deque(maxlen=100)
banning_IP                  = ""
target_server_ports_queue   = deque(maxlen=100)


# Configure logging to write to a file
def setup_logger():
    # Create a logger
    logger = logging.getLogger("daily_logger")
    logger.setLevel(logging.INFO)

    # Create a handler that rotates daily
    handler = TimedRotatingFileHandler(
        "capyknock.log",    # Log file name
        when="midnight",    # Rotate at midnight
        interval=1,         # Every 1 day
        backupCount=15      # Keep that number of files
    )
    
    # Set log format
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    handler.setFormatter(formatter)

    # Add handler to logger
    logger.addHandler(handler)
    return logger

# Check if a string is a valid IP address
def check_ip(ip_str):
    try:
        ip_obj = ipaddress.ip_address(ip_str)
        if isinstance(ip_obj, ipaddress.IPv4Address):
            return True
        elif isinstance(ip_obj, ipaddress.IPv6Address):
            return True
    except ValueError:
        return False

# Check if a port is a valid IP port
def check_port(port):
    try:
        port = int(port)  # ensure it's an integer
        if 1 <= port <= 65535:
            return True
        else:
            return False
    except ValueError:
        return False



# Custom logging
def printlog(message):
    print(message)              # Print to console
    logs.info(message)          # Log to file


# Load configuration, available parameters will be:
#       {
#         "users": 
#         [
#           {
#             "username"     		: "",
#       	  "nickname"     		: "",
#       	  "udpkey"       		: "",
#       	  "otpkey"       		: "",
#       	  "target_server_ip"	: "",
#       	  "target_server_port"	: ""
#           }
#         ]
#       }
def loadconf():
    with open('capyknock_server-conf.json', 'r') as file:
        return json.load(file)

# Wait for s seconds and print dots
def waitingforthesun(s):        
    print(f"Closing in few seconds", end="", flush=True)
    for _ in range(int(s)):
        time.sleep(1)
        print(f".", end="", flush=True)
    print("")

# Loop the nested JSON from the configuration file
# and return the user.
#
# Example:
#    user = get_user(user_conf, "QMQsrABBpkzunySvkzmizCw1")
#    if(user):
#        printlog(f"username: {user['username']}")
#        printlog(f"nickname: {user['nickname']}")
#        printlog(f"udpkey: {user['udpkey']}")
#        printlog(f"otpkey: {user['otpkey']}")
#        printlog(f"target_server_ip: {user['target_server_ip']}")
#        printlog(f"target_server_port: {user['target_server_port']}")
#
def get_user(user_conf, usr):
    for user in user_conf['users']:
        if(str(user['username'])==str(usr)):
            return user
    return

# Loop the nested JSON from the configuration file
# and store in the target_server_ports.
#
def load_target_server_ports(user_conf):
    global target_server_ports_queue
    
    for user in user_conf['users']:
        if(user['target_server_port']) not in target_server_ports_queue:
            target_server_ports_queue.append(user['target_server_port'])
    return


# Handle the packet and return IP and payload in JSON
def handle_packet(packet):
    global incoming_IP_queue
    global incoming_JSON_queue
    global bannedip_queue
    global banning_IP
    
    if packet.haslayer('UDP'):
        udp_payload = bytes(packet[UDP].payload)
        
        try:
            # Is expected a JSON payload in the UDP
            json_message = json.loads(udp_payload)
            
            # If the banip keyword is used
            if "banip" in json_message:
                # Process only request from localhost interface, to avoid that a remote user can abuse of the ban feature
                if(packet[IP].src == "127.0.0.1"):
                    banning_IP = json_message['banip']
                    printlog(f" > Received banning request for IP address : {json_message['banip']}")
            # If the usrnm keyword is used            
            elif "usrnm" in json_message:
                printlog(f" > Received UDP message from username : {json_message['usrnm']} from IP {packet[IP].src}")
                
                # Bundle IP and JSON packet data into one object so they can never desynchronize
                packet_data = {
                    "src_ip": packet[IP].src,
                    "json": json_message
                }
                
                try:
                    # Non-blocking put; if queue is full, drop packet rather than crashing
                    incoming_IP_JSON_queue.put_nowait(packet_data)
                except Exception:
                    printlog(" >>>> Server packet queue full. Dropping incoming knock.")
            
            else:
                json_message = ""
            
        except Exception as e:
            printlog(f"Failed to decrypt or parse message: {e} payload bytes : {udp_payload}")

##### Main #####

# Set current time and start logging
current_time = time.time()
logs = setup_logger()

printbanner("welcome_banner")
printlog("[*] Importing modules...")
          
try:
    global allowedip_queue
    
    # Load configuration parameters
    printlog(f"[*] Loading conf file...")
    user_conf = loadconf()
    
    # Load all the load_target_server_port(s) from the configuration file
    load_target_server_ports(user_conf)
    
    # Cleanup and load firewall
    printlog(f"[*] Cleanup firewall...")
    for load_target_server_port in target_server_ports_queue:
        cleanup_firewall(load_target_server_port)
    
    printlog(f"[*] Loading firewall...")
    for load_target_server_port in target_server_ports_queue:
        load_firewall_ip(load_target_server_port)
    
    printlog(f"[*] Available interfaces...")
    for i, iface in enumerate(conf.ifaces.values()):
        printlog(f"      if{i}: {iface.name}")
    
    # Choose the interface number you want (e.g., 1)
    iface_number1 = int(user_conf['listeninginterface'])
    iface_number2 = int(user_conf['locallisteninginterface'])
    iface_name = [str(list(conf.ifaces.values())[iface_number1].name), str(list(conf.ifaces.values())[iface_number2].name)]
    printlog(f"[*] Sniffer started on interface : {iface_name}")
    
    # Create an AsyncSniffer instance
    sniffer = AsyncSniffer(iface=iface_name, filter="udp dst port "+str(user_conf['listeningport']), prn=handle_packet, store=False)
    printlog(f"[*] Looking for UDP packets on port {str(user_conf['listeningport'])}")
    
    # Start sniffing in the background
    sniffer.start()
    
    ##### Loop #####
    try:    
        while True:
                ##############################################################
                # These global variables are written by the handle_packet
                if(banning_IP):
                    printlog(f" >> Processing ban of ip address : {banning_IP}")
                    if banning_IP in allowedip_queue:
                        printlog(f" >>> IP address : {banning_IP} found in the queue. Banned.")
                        bannedip_queue.append(banning_IP)
                        for load_target_server_port in target_server_ports_queue:
                            action_block_ip(banning_IP,load_target_server_port)
                    banning_IP = ""
                
                
                try:
                    packet_item = incoming_IP_JSON_queue.get(timeout=10)
                    incoming_IP = packet_item["src_ip"]
                    incoming_JSON = packet_item["json"]
                except Empty:
                    # No packets arrived during this 1-second interval, check periodic timers
                    incoming_IP = ""
                    incoming_JSON = ""
                
                if(incoming_IP and incoming_JSON):
                    
                    # Look for the user
                    user = get_user(user_conf, incoming_JSON['usrnm'])
                    if(user):
                        printlog(f" >> Found user : {user['username']} / {user['nickname']}")
                        
                        # Get keys for the identified user
                        cipher = Fernet(user['udpkey'].encode())
                        totp = pyotp.TOTP(user['otpkey'].encode())
                        
                        # Decrypt payload
                        try:
                            decrypt_payload = cipher.decrypt(incoming_JSON['payload'].encode())
                            decrypt_payload = decrypt_payload.decode()
                            printlog(f" >>> Decrypted payload : {decrypt_payload}, len : {len(decrypt_payload)}")
                            
                            #Validate payload content
                            if(len(decrypt_payload)>500):
                                printlog(" >>>> Payload length exceed maximum value")
                                decrypt_payload = ""
                            
                            # Load JSON
                            json_payload = json.loads(decrypt_payload)
                                                        
                            # Get OTP code
                            otp_input = str(json_payload['otpcode']).strip()
                            if not otp_input.isdigit():
                                printlog(" >>>> Only digits are allowed")
                            elif otp_input == "":
                                printlog(" >>>> The OTP code cannot be blank")
                            elif len(str(otp_input))!=6:
                                printlog(" >>>> The OTP code must have 6 digits")
                            else:
                                printlog(f" >>>> Format of OTP code is valid")
                                otp_value = int(otp_input)
                                if(totp.verify(otp_value)):
                                    ##############################################################
                                    # Process here firewall manipulation, the following parameters
                                    # are available.
                                    #
                                    #   incoming_IP
                                    #   otp_value
                                    #   json_payload['trgsrvip']
                                    #   json_payload['trgsrvport']
                                    #   json_payload['myip']
                                    #   json_payload['hash']
                                    #   user['target_server_ip']
                                    #   user['target_server_port']
                                    
                                    # Verify that the OTP code has not already being processed
                                    if otp_value not in otp_queue:
                                        printlog(f" >>>>> Authentication succesfull, OTP code is valid.")        
                                        otp_queue.append(otp_value)
                                        
                                        # Verify that the IP address is not in the list of banned ones
                                        if incoming_IP not in bannedip_queue:
                                            printlog(f" >>>>>> The IP address is not banned")
                                            
                                            # Verify that target server match the allowed one in the server configuration
                                            if(check_ip(json_payload['trgsrvip']) and check_port(json_payload['trgsrvport'])):
                                            
                                                if(json_payload['trgsrvip'] == user['target_server_ip']):
                                                    printlog(f" >>>>>> Target server IP address match")
                                                    
                                                    # Verify that target port match the allowed one in the server configuration
                                                    if(json_payload['trgsrvport'] == user['target_server_port']):
                                                        printlog(f" >>>>>> Target server IP port match")
                                                        # At this stage we can manipulate the firewall
                                                        if((json_payload['myip'] != "") and (check_ip(json_payload['myip']))):
                                                            printlog(f" >>>>>>> Open firewall rule for IP address in the JSON")
                                                            if(action_allow_ip(json_payload['myip'], user['target_server_port'])):
                                                                printlog(f" >>>>>>> The IP address has been included in the allow list")
                                                            else:
                                                                printlog(f" >>>>>>> The IP address is already included in the allow list or has not been added in the firewall.")
                                                        else:
                                                            printlog(f" >>>>>>> Open firewall rule for IP address in the IP packet")
                                                            if(action_allow_ip(incoming_IP, user['target_server_port'])):
                                                                printlog(f" >>>>>>> The IP address has been included in the allow list")
                                                            else:
                                                                printlog(f" >>>>>>> The IP address is already included in the allow list or has not been added in the firewall.")
                                                
                                    else:
                                        printlog(f" >>>>> Authentication failed, OTP code already used.")
    
                                else:
                                    printlog(f" >>>>> Authentication failed, OTP code is invalid.")
                                    
                        except Exception as e:
                            printlog(f" >>> Failed to decrypt message {e}") 
                    else:
                        printlog(f" >> Not found user : {incoming_JSON['usrnm']}")
                    

                    # Once processed, reset values
                    incoming_IP = ""
                    incoming_JSON = ""
                    
                ##############################################################
                # Once every 12 hours
                if((time.time()-current_time)>(12*60*60)):
                    for load_target_server_port in target_server_ports_queue:
                        cleanup_firewall(load_target_server_port)
                    for load_target_server_port in target_server_ports_queue:
                        load_firewall_ip(load_target_server_port)
                    printlog(f" > Periodical cleanup and reload the firewall")
                    current_time = time.time()
                pass
            
    except KeyboardInterrupt:
        sniffer.stop() 
        printlog("Stopping sniffer.")
        waitingforthesun(30)
                       
    except Exception as e:
       sniffer.stop()         
       printlog(f"Error message : {e}")
       waitingforthesun(30)
    

except Exception as e:
            printlog(f"Error message : {e}")
            waitingforthesun(30)