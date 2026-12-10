# Concept: Encapsulation (sending) & De-encapsulation (receiving) across layers
# What to observe:
#   - Going down the sender's stack, each layer wraps a header around the payload:
#     Data -> Segment (TCP) -> Packet (IP) -> Frame (MAC) -> Bits.
#   - Going up the receiver's stack, each layer strips ONLY its own header
#     in the exact reverse order until the original message is recovered.
# How to run: python ComputerNetworks/code/03_encapsulation.py
# Try this:
#   1. Change `message` to "POST /login" and trace the nested headers.
#   2. Add a simulated "L2 Switch" step that reads only the MAC header.

def encapsulate(data):
    print("=== SENDER: Encapsulation (Top -> Bottom) ===")
    print(f"  [L7 Application] Data:    {data}")
    segment = f"[TCP:src=51234,dst=80 | {data}]"
    print(f"  [L4 Transport]   Segment: {segment}")
    packet = f"[IP:192.168.1.5->93.184.216.34 | {segment}]"
    print(f"  [L3 Network]     Packet:  {packet}")
    frame = f"[MAC:AA:11->BB:22 | {packet}]"
    print(f"  [L2 Data Link]   Frame:   {frame}")
    bits = " ".join(f"{ord(c):08b}" for c in frame[:4]) + " ... (bits on wire)"
    print(f"  [L1 Physical]    Bits:    {bits}\n")
    return frame

def strip_layer(wrapped, prefix):
    # Remove outermost "[HEADER | ...]" wrapper to reveal inner payload
    inner = wrapped.split(" | ", 1)[1][:-1]
    header = wrapped.split(" | ", 1)[0] + "]"
    print(f"  [{prefix}] Stripped {header} -> passed up: {inner}")
    return inner

def de_encapsulate(frame):
    print("=== RECEIVER: De-encapsulation (Bottom -> Top) ===")
    packet = strip_layer(frame, "L2 Data Link")
    segment = strip_layer(packet, "L3 Network  ")
    data = strip_layer(segment, "L4 Transport")
    print(f"  [L7 Application] Received: {data}")

if __name__ == "__main__":
    message = "GET /index.html"
    wire_frame = encapsulate(message)
    de_encapsulate(wire_frame)
