# Concept: FIFO vs. LRU Page Replacement & Belady's Anomaly
# What to observe:
#   - On the sequence [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]:
#     * FIFO gets WORSE when you add RAM (3 frames = 9 faults, 4 frames = 10 faults!).
#     * LRU NEVER suffers Belady's Anomaly (more frames = fewer or equal faults).
# How to run: python OS/code/14_page_replacement_belady.py
# Try this:
#   1. Test sequence [1, 2, 3, 4, 1, 2] with 3 frames and verify both get 6 faults.
#   2. Increase frames to 5 and verify both drop to 5 cold-miss faults.

from collections import deque

def sim_fifo(pages, cap):
    frames, q, faults = set(), deque(), 0
    for p in pages:
        if p not in frames:
            faults += 1
            if len(frames) == cap:
                frames.remove(q.popleft())  # Evict oldest loaded page
            frames.add(p); q.append(p)
    return faults

def sim_lru(pages, cap):
    recent, faults = [], 0  # End of list = most recently used
    for p in pages:
        if p in recent:
            recent.remove(p)  # Hit: refresh recency
        else:
            faults += 1
            if len(recent) == cap:
                recent.pop(0)  # Evict least recently used (front)
        recent.append(p)
    return faults

if __name__ == "__main__":
    seq = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    print(f"Sequence: {seq}\n")
    for cap in (3, 4):
        print(f"Frames = {cap} | FIFO faults = {sim_fifo(seq, cap):2d} | LRU faults = {sim_lru(seq, cap):2d}")
