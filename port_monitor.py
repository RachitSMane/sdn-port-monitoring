from pox.core import core
import pox.openflow.libopenflow_01 as of
import time

log = core.getLogger()

LOG_FILE = "/home/rachit/port_monitor_log.txt"

def write_to_file(message):
    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")

def get_time():
    return time.strftime("%Y-%m-%d %H:%M:%S")

def _handle_ConnectionUp(event):
    msg = f"[{get_time()}] Switch {event.dpid} connected"
    log.info(msg)
    write_to_file(msg)

def _handle_ConnectionDown(event):
    msg = f"[{get_time()}] Switch {event.dpid} disconnected"
    log.info(msg)
    write_to_file(msg)

def _handle_PortStatus(event):
    port = event.ofp.desc.port_no
    state = event.ofp.desc.state

    if state == 1:
        msg = f"[{get_time()}] WARNING: PORT {port} is DOWN"
    else:
        msg = f"[{get_time()}] PORT {port} is UP"

    log.info(msg)
    write_to_file(msg)

def launch():
    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)
    core.openflow.addListenerByName("ConnectionDown", _handle_ConnectionDown)
    core.openflow.addListenerByName("PortStatus", _handle_PortStatus)

    log.info("Enhanced Port Monitoring Controller Started")