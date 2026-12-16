# Concept: Multi-Level Feedback Queue (MLFQ) CPU Scheduling
# What to observe:
#   - Both "VSCode" (interactive I/O) and "VideoEnc" (CPU-bound) start in Q3.
#   - VideoEnc uses its full quantum without yielding, so it sinks Q3 -> Q2 -> Q1.
#   - VSCode yields for I/O before its quantum expires, so it STAYS in Q3
#     and immediately preempts VideoEnc whenever you type a key!
# How to run: python OS/code/09_mlfq_demo.py
# Try this:
#   1. Change `BOOST_EVERY = 20` to `BOOST_EVERY = 8` and see VideoEnc jump to Q3.
#   2. Make VSCode take 3ms per keystroke (> Q3 quantum=2) and watch it demote!

from collections import deque

QUANTA = {3: 2, 2: 4, 1: 8}
BOOST_EVERY = 20

queues = {3: deque(), 2: deque(), 1: deque()}
# [name, remaining_cpu, io_wait, is_interactive]
jobs = {"VSCode": [6, 0, True], "VideoEnc": [18, 0, False]}
queues[3].extend(["VSCode", "VideoEnc"])

t = 0
while any(j[0] > 0 for j in jobs.values()):
    if t > 0 and t % BOOST_EVERY == 0:  # Rule 5: Periodic Priority Boost
        for q in (2, 1):
            while queues[q]:
                name = queues[q].popleft()
                queues[3].append(name)
                print(f"t={t:2d}: [BOOST] {name} moved to Q3")

    # Wake up any interactive job whose I/O wait finished
    for name, st in jobs.items():
        if st[2] and st[0] > 0 and st[1] > 0:
            st[1] -= 1
            if st[1] == 0:
                queues[3].append(name)

    level = next((q for q in (3, 2, 1) if queues[q]), None)
    if level is None:
        t += 1; continue

    name = queues[level].popleft()
    st = jobs[name]
    run = 1 if st[2] else min(QUANTA[level], st[0])  # Interactive yields after 1ms
    st[0] -= run
    print(f"t={t:2d}..{t+run:2d}: Running {name:8s} in Q{level} (rem={st[0]})")
    t += run

    if st[0] > 0:
        if st[2]:
            st[1] = 3  # Sleep 3ms waiting for next keystroke -> stays in Q3!
        else:
            nxt = max(1, level - 1)  # Used full quantum -> demote!
            queues[nxt].append(name)
            if nxt != level:
                print(f"       -> {name} demoted Q{level} -> Q{nxt}")
