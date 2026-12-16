# Operating Systems — Question Log

Total: 14 | 🔴 13 | 🟡 1 | 🟢 0

---

### Q1 — System Calls & Traps — Beginner
- **Date:** 2026-12-13
- **Why logged:** wrong, flagged by me
- **Question:** Why is making 1,000,000 separate `write()` system calls much slower than buffering in User Space and making 1 `write()` system call?
- **My answer:** *(Didn't know)*
- **Correct answer:** Every system call triggers a **User ↔ Kernel mode switch** (saving/restoring CPU registers, flipping the hardware mode bit, jumping to the kernel trap handler, validating args)—costing hundreds/thousands of CPU cycles (10×–100× slower than a normal user-space function call). Buffering avoids repeating that mode-switch overhead.
- **Why I got it wrong / key insight:** Crossing the User/Kernel boundary via a `syscall` trap is expensive; batching/buffering minimizes mode switches.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q2 — System Calls & Traps — Beginner
- **Date:** 2026-12-13
- **Why logged:** partial, flagged by me
- **Question:** (1) Difference between System Call and Hardware Interrupt? (2) Why doesn't a buggy `while True: pass` script freeze the whole computer forever?
- **My answer:** (1) Syscall is software-triggered & synchronous; hardware interrupt is external hardware-triggered & asynchronous. (2) *(Didn't know)*
- **Correct answer:** (2) Even if an app never makes a syscall, the hardware **Timer Interrupt** fires every few milliseconds, forcibly switching the CPU into **Kernel Mode** so the OS Scheduler can pause the infinite loop and let other apps (or your terminal to kill it) run.
- **Why I got it wrong / key insight:** The **Timer Interrupt** is how the OS guarantees it never loses control of the CPU to a greedy user process.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q3 — System Calls & Traps — Beginner
- **Date:** 2026-12-13
- **Why logged:** flagged by me
- **Question:** Why does a `syscall` trap jump to a fixed, OS-controlled entry point in the Kernel rather than letting the app pick any kernel address?
- **My answer:** Letting an untrusted app pick any kernel address would hand over hardware control; a fixed entry point lets the kernel switch to a safe kernel stack, save CPU state, and validate the syscall number & arguments.
- **Correct answer:** A fixed trap-table entry point ensures untrusted user code cannot bypass permission checks or jump mid-function into privileged kernel code—the kernel always saves CPU state, validates the syscall number/args, and runs safely.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Fixed entry point = hardware-enforced gatekeeper into Kernel Mode.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q4 — Processes & PCB — Beginner
- **Date:** 2026-12-13
- **Why logged:** partial
- **Question:** Where in a process's memory layout (Text, Data, Heap, or Stack) do (1) local variables in a function, (2) `malloc`/`new` dynamic memory, and (3) compiled machine instructions live?
- **My answer:** (1) Text, (2) Heap, (3) Stack.
- **Correct answer:** (1) **Stack** (function frames & local vars — grows down), (2) **Heap** (dynamic `malloc`/`new` — grows up), (3) **Text** (compiled code instructions, read-only).
- **Why I got it wrong / key insight:** Swapped Stack and Text. Memory trick: **Stack** = call stack / local vars ("Stack Overflow" from recursion); **Text** = the program's code text.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q5 — Threads & Concurrency Basics — Beginner
- **Date:** 2026-12-13
- **Why logged:** partial
- **Question:** In the same process, (1) can Thread 2 see changes Thread 1 makes to a global/Heap variable, and (2) can Thread 2 overwrite Thread 1's local variable `x = 5` inside a function?
- **My answer:** (1) Yes (shared memory); (2) Yes, because sibling threads share memory and variables.
- **Correct answer:** (1) **Yes** — Data (globals) and Heap are shared across all threads in the process. (2) **No** (normally) — local variables live on the **Stack**, and **each thread has its own private Stack** (along with its own Registers and Program Counter).
- **Why I got it wrong / key insight:** Threads share **Text, Data, Heap, Open Files**, NOT the **Stack**! Each thread needs its own Stack so its function calls and local variables don't collide.
- **Status:** 🟡 Revised once
- **Revision history:** 2026-12-14 — Correct in Beginner Exit Quiz (shared Text/Data/Heap vs private Stack/Registers/PC)

### Q6 — File Systems & I/O Basics — Beginner
- **Date:** 2026-12-14
- **Why logged:** flagged by me
- **Question:** Why does renaming a 10 GB movie take < 1 ms? Where is the filename stored, and where are file size & permissions stored?
- **My answer:** Renaming only changes the name in the directory lookup table, not the actual data; filename is in the directory table, while size & permissions are in the inode.
- **Correct answer:** Renaming only updates the **Directory** (`Filename → Inode #`) entry; the 10 GB of disk blocks don't move. **Filename** lives in the **Directory**; **metadata** (size, permissions, owner, block pointers) lives in the **Inode**.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Inodes do NOT store filenames—directories map names to inode numbers.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q7 — File Systems & I/O Basics — Beginner
- **Date:** 2026-12-14
- **Why logged:** wrong
- **Question:** If `notes.txt` and `backup.txt` are hard links pointing to Inode #4821, what happens when you delete `notes.txt`? Can you still read via `backup.txt`?
- **My answer:** Deleting one file deletes the pointers so we can't read from the other file.
- **Correct answer:** **No — the data is NOT erased!** Deleting `notes.txt` only removes its directory entry and decrements the inode's **link count** (`2 → 1`). The OS only frees the inode and disk blocks when the **link count reaches `0`**, so `backup.txt` still reads the file normally.
- **Why I got it wrong / key insight:** Hard links are reference-counted; deleting one name just unlinks that name (`unlink()`), leaving the inode alive until all links are gone.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q8 — Process Creation & IPC — Intermediate
- **Date:** 2026-12-16
- **Why logged:** wrong, flagged by me
- **Question:** In `pid = fork(); if (pid == 0) printf("A"); else printf("B");`, which process prints `"A"`, which prints `"B"`, and can you guarantee the order?
- **My answer:** *(Didn't understand)*
- **Correct answer:** **Child** prints `"A"` (`fork()` returns `0` to the child); **Parent** prints `"B"` (`fork()` returns the child's positive PID to the parent). **Order is NOT guaranteed** because the **OS CPU Scheduler** decides which process runs first after `fork()`.
- **Why I got it wrong / key insight:** `fork()` is called once and returns *twice*—`0` in the child, `child_pid` in the parent—and both resume at the exact next line concurrently.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q9 — Advanced CPU Scheduling — Intermediate
- **Date:** 2026-12-16
- **Why logged:** flagged by me
- **Question:** Why does MLFQ need Rule 5 (Periodic Priority Boost every `S` seconds)? What two problems would happen without it?
- **My answer:** Prevents long-term starvation of lower-priority queues if many I/O-intensive processes keep arriving and staying in higher queues.
- **Correct answer:** (1) **Prevents starvation** of `Q1` when lots of interactive/I/O jobs keep `Q3`/`Q2` busy. (2) **Adapts to behavior changes** — if a CPU-heavy job later becomes interactive, the boost lets it stay in `Q3` instead of being stuck in `Q1` forever.
- **Why I got it wrong / key insight:** *(Mostly right — flagged for revision)* Two reasons for periodic boost: **anti-starvation** + **behavior change**.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q10 — Advanced CPU Scheduling — Intermediate
- **Date:** 2026-12-16
- **Why logged:** flagged by me
- **Question:** On an 8-core CPU, why does the OS try to keep Thread A on Core 2 (Processor Affinity) instead of bouncing it across random cores?
- **My answer:** Each thread warms up the CPU cache and TLB on that core; bouncing to another core causes cache/TLB misses and forces rebuilding them from scratch.
- **Correct answer:** Keeping a thread on the same core (**Processor Affinity**) preserves its warm **L1/L2 cache** and **TLB** entries, avoiding expensive cold cache misses on other cores.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Processor affinity = keep L1/L2 cache & TLB warm.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q11 — Race Conditions & Critical Sections — Intermediate
- **Date:** 2026-12-16
- **Why logged:** flagged by me
- **Question:** Why is `while locked: pass; locked = True` unsafe, and how does hardware `CAS` fix it?
- **My answer:** `CAS(addr, expected, new)` checks if `addr` still equals `expected` and updates it atomically; if another thread modified it, CAS rejects and the thread retries.
- **Correct answer:** The plain boolean lock fails because two threads can both see `locked == False` before either sets `locked = True` (context switch in between!). Hardware **`CAS`** performs the **check + swap as one indivisible CPU instruction**, so only one thread can win.
- **Why I got it wrong / key insight:** *(Mostly right — flagged for revision)* Remember *both* why the plain flag fails (non-atomic check-then-set) and how CAS fixes it (1 indivisible hardware step).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q12 — Race Conditions & Critical Sections — Intermediate
- **Date:** 2026-12-16
- **Why logged:** flagged by me
- **Question:** Define the 3 requirements of a safe Critical Section: Mutual Exclusion, Progress, and Bounded Waiting.
- **My answer:** Mutual Exclusion = at most 1 thread in critical section; Progress = if nobody is inside, a waiting thread is allowed to enter; Bounded Waiting = a thread won't starve while newer threads keep entering.
- **Correct answer:** **Mutual Exclusion** (max 1 thread in CS at a time); **Progress** (if CS is free, waiting threads can decide who enters next without hanging); **Bounded Waiting** (limit on how many times others can enter before a waiting thread gets its turn — no starvation).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* All 3 rules are required for a correct lock/synchronization algorithm.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q13 — Synchronization Primitives — Intermediate
- **Date:** 2026-12-16
- **Why logged:** wrong
- **Question:** In Producer-Consumer, why is `while len(queue) == 0: pass` while holding the Mutex disastrous, and how does `wait(cond, mutex)` fix it?
- **My answer:** *(Didn't know)*
- **Correct answer:** Spinning while holding the Mutex **deadlocks** (the Producer can never acquire the Mutex to add an item!) and burns 100% CPU. **`wait(cond, mutex)`** atomically **unlocks the Mutex and puts the Consumer to sleep** until the Producer adds an item and calls `signal()`, then re-acquires the Mutex upon waking.
- **Why I got it wrong / key insight:** Never sleep or busy-wait while holding a Mutex; Condition Variables atomically release the Mutex + sleep.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q14 — Synchronization Primitives — Intermediate
- **Date:** 2026-12-16
- **Why logged:** flagged by me
- **Question:** In Readers-Writers, can 10 Readers access shared data at once, and what must happen before a Writer enters?
- **My answer:** Yes, 10 readers can read at once because reads don't mutate data; before a writer enters, active readers/writers must finish and new readers shouldn't starve the writer.
- **Correct answer:** **Yes** — concurrent reads don't conflict. A **Writer** needs **exclusive** access (0 active readers, 0 other writers); blocking new readers when a writer is waiting prevents **writer starvation**.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Shared reads, exclusive writes; watch out for writer starvation.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*
