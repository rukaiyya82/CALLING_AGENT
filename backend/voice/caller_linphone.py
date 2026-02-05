import subprocess
import time
from config.sip_config import LINPHONE_PATH, SIP_USERNAME, SIP_PASSWORD, SIP_DOMAIN

def make_call(phone_number, duration=20):
    """
    Make a call using Linphone CLI.
    duration: how long to wait before hanging up (seconds)
    """
    cmd = [
        LINPHONE_PATH,
        "-u", f"{SIP_USERNAME}@{SIP_DOMAIN}",
        "-p", SIP_PASSWORD,
        "-s", phone_number
    ]
    print(f"Calling {phone_number} ...")
    
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    # Wait for the call duration
    time.sleep(duration)
    
    # End the call
    process.terminate()
    print(f"Call ended: {phone_number}")