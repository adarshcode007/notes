# Concept: How a Hub broadcasts vs. how a Switch learns MAC addresses
# What to observe:
#   - A Hub blindly sends every frame to ALL other ports every time.
#   - A Switch starts with an empty MAC table (floods unknown targets),
#     learns each sender's port as traffic arrives, and then forwards
#     future frames ONLY to the destination port.
# How to run: python ComputerNetworks/code/02_hub_vs_switch.py
# Try this:
#   1. Add a 4th device on port 4 and send a frame to it before it ever speaks.
#   2. Send a second frame from Bob to Alice and see that zero flooding happens.

PORTS = {1: "MAC_ALICE", 2: "MAC_BOB", 3: "MAC_CAROL"}

def hub_forward(src_port, src_mac, dst_mac):
    # Hub has no memory: shouts to every port except where it came from
    targets = [p for p in PORTS if p != src_port]
    print(f"  [Hub]    {src_mac} -> {dst_mac}: sent to ports {targets}")

class Switch:
    def __init__(self):
        self.mac_table = {}  # Maps MAC address -> port number

    def forward(self, src_port, src_mac, dst_mac):
        self.mac_table[src_mac] = src_port  # Learn where sender lives
        if dst_mac in self.mac_table:
            out_port = self.mac_table[dst_mac]
            print(f"  [Switch] {src_mac} -> {dst_mac}: sent ONLY to port [{out_port}]")
        else:
            targets = [p for p in PORTS if p != src_port]
            print(f"  [Switch] {src_mac} -> {dst_mac}: unknown dst, flooded to {targets}")

if __name__ == "__main__":
    traffic = [
        (1, "MAC_ALICE", "MAC_BOB"),    # 1st frame: Switch doesn't know Bob yet
        (2, "MAC_BOB",   "MAC_ALICE"),  # Bob replies: Switch now knows both Alice & Bob
        (1, "MAC_ALICE", "MAC_BOB"),    # 2nd frame to Bob: Switch knows Bob's port!
        (3, "MAC_CAROL", "MAC_ALICE"),  # Carol -> Alice: Alice is already in MAC table
    ]
    print("=== Hub ===")
    for frame in traffic:
        hub_forward(*frame)

    print("\n=== Switch ===")
    sw = Switch()
    for frame in traffic:
        sw.forward(*frame)
    print(f"  Learned MAC table: {sw.mac_table}")
