# Operating Systems — Question Log

Total: 31 | 🔴 30 | 🟡 1 | 🟢 0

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

### Q15 — Deadlocks — Intermediate
- **Date:** 2026-12-17
- **Why logged:** partial
- **Question:** Thread 1 locks `A` then `B`; Thread 2 locks `B` then `A`. Which Coffman condition causes this deadlock, and what 1-line fix makes deadlock impossible?
- **My answer:** Hold and wait; didn't know the fix.
- **Correct answer:** **Circular Wait** (`T1` waits for `B` held by `T2`, `T2` waits for `A` held by `T1`). **1-line fix (Lock Ordering):** Make Thread 2 lock **`A` then `B`** too (always acquire locks in consistent global order), which breaks **Circular Wait**.
- **Why I got it wrong / key insight:** **Lock Ordering** (`A` before `B` everywhere) is the #1 practical way to break **Circular Wait** and prevent deadlocks.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q16 — Deadlocks — Intermediate
- **Date:** 2026-12-17
- **Why logged:** flagged by me
- **Question:** With `Available = 3` printers (`P1` holds 2, needs 4; `P2` holds 1, needs 2), is this a Safe State and in what order can they finish?
- **My answer:** Yes, Safe State: give 2 to `P2` first; when `P2` finishes, `Available` becomes 4, which satisfies `P1` (`<P2, P1>`).
- **Correct answer:** **Yes (Safe State)** — Safe sequence **`<P2, P1>`**: `P2` needs `2 <= 3`, finishes and returns `1` held printer (`Available = 3 + 1 = 4`), which satisfies `P1` (`4 <= 4`).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Banker's Algorithm checks if at least one safe sequence exists where every process can finish.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q17 — Virtual Memory & Paging — Intermediate
- **Date:** 2026-12-17
- **Why logged:** wrong, flagged by me
- **Question:** With 4 KB (`4,096`B) pages, if Virtual Address `8,500` maps Page `2 → Frame 10`, what are Page #, Offset, and the Physical Address?
- **My answer:** *(Didn't know)*
- **Correct answer:** `p = 8500 // 4096 = 2`; `d = 8500 % 4096 = 308`. Physical Address = `(Frame 10 × 4096) + 308 = 40960 + 308 = 41,268`.
- **Why I got it wrong / key insight:** `p = addr // page_size`, `d = addr % page_size`, `phys = (frame * page_size) + d` (offset never changes!).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q18 — Page Replacement & Thrashing — Intermediate
- **Date:** 2026-12-17
- **Why logged:** partial, flagged by me
- **Question:** With 3 empty frames and sequence `1, 2, 3, 4, 1, 2`: under FIFO, which page is evicted when `4` arrives, total page faults, and does LRU get fewer or the same?
- **My answer:** FIFO evicts page 1, total 3 page faults; LRU gets the same.
- **Correct answer:** FIFO evicts page `1` when `4` arrives, and total page faults = **6** (`1, 2, 3` are 3 initial cold faults + `4, 1, 2` each miss!). LRU also gets **6** faults here.
- **Why I got it wrong / key insight:** Don't forget to count the initial empty-frame loads (`1, 2, 3`) as page faults too—every miss in RAM is a page fault!
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q19 — Page Replacement & Thrashing — Intermediate
- **Date:** 2026-12-17
- **Why logged:** flagged by me
- **Question:** (1) Why do real OSes use Clock (Second-Chance) instead of exact LRU? (2) What is Belady's Anomaly, and which algorithm suffers from it?
- **My answer:** (1) Exact LRU must update timestamps/order on every memory access (too much overhead), whereas Clock uses a `Ref` bit and evicts pages with `Ref=0`. (2) Belady's Anomaly = giving more RAM frames increases page faults; FIFO suffers from it because it evicts oldest pages regardless of usage.
- **Correct answer:** (1) **Clock** only needs 1 hardware `Reference` bit per page (set to `1` on access; on eviction scan, `1 → 0` and skip, `0 → evict`), avoiding exact LRU's per-access timestamp/linked-list overhead. (2) **Belady's Anomaly** occurs in **FIFO** (not LRU/OPT, which are stack algorithms) when increasing frames *increases* page faults (e.g. `1,2,3,4,1,2,5,1,2,3,4,5`: 3 frames → 9 faults, 4 frames → 10 faults).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Clock = cheap `Ref`-bit LRU approximation; Belady's = FIFO can get *worse* with more RAM.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q20 — Page Replacement & Thrashing — Intermediate
- **Date:** 2026-12-17
- **Why logged:** flagged by me
- **Question:** When combined Working Sets (10 GB) exceed physical RAM (8 GB), what happens to CPU utilization and disk activity during Thrashing, and how does the OS recover?
- **My answer:** Thrashing occurs: loading A's page evicts B's needed page in a loop, OS spends all its time resolving page faults, and CPU utilization collapses.
- **Correct answer:** **Disk activity spikes to ~100%** (constant swapping) while **CPU utilization collapses** (processes are stuck Waiting on disk I/O). To recover, the OS **reduces multiprogramming** (suspends/swaps out whole processes so remaining ones fit in RAM) or invokes the **OOM Killer** to terminate memory hogs.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Thrashing = `sum(Working Sets) > RAM`; fix by suspending processes or killing via OOM Killer.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q21 — Page Replacement & Thrashing — Intermediate
- **Date:** 2026-12-17
- **Why logged:** wrong
- **Question:** With 3 empty frames and sequence `1, 2, 3, 1, 4, 2`, under FIFO how many page faults occur and which page is evicted when `4` arrives?
- **My answer:** 5 page faults; `2` gets evicted when `4` arrives.
- **Correct answer:** **4 page faults** and **`1`** gets evicted! On `1, 2, 3` (3 faults), `1` is a **HIT**—in **FIFO**, a hit does *not* refresh `1`'s age (`1` is still the oldest loaded page, unlike LRU!). So `4` evicts **`1`** (`[2, 3, 4]`), and `2` is also a hit.
- **Why I got it wrong / key insight:** Treated FIFO like LRU on a hit! In **FIFO**, a page hit never changes queue order—only **LRU** moves a hit to most-recent.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q22 — Page Replacement & Thrashing — Intermediate
- **Date:** 2026-12-17
- **Why logged:** flagged by me
- **Question:** (1) How does the Clock algorithm decide whether to skip or evict a page? (2) What is Thrashing and how does the OS recover?
- **My answer:** (1) Circular list with a `Ref` bit: if `1`, set to `0` and move forward; if `0`, evict. (2) Total working set exceeds RAM so OS spends all its time resolving page faults; OS suspends/removes some processes so others fit in RAM.
- **Correct answer:** (1) **Clock** scans a circular list of frames: if `Ref == 1`, clear to `0` and advance (second chance); if `Ref == 0`, evict. (2) **Thrashing** happens when `sum(Working Sets) > RAM`; OS recovers by suspending/swapping out processes (or OOM Killer) and ensuring active working sets fit in RAM.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Clock = `Ref`-bit second chance; Thrashing = suspend processes to restore `Working Set <= RAM`.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q23 — Kernel Locks & Lock-Free Concurrency — Advanced
- **Date:** 2026-12-18
- **Why logged:** flagged by me
- **Question:** Why is a Spinlock disastrous on a 1-core CPU, yet faster than a Blocking Mutex on an 8-core CPU for a 10 ns critical section?
- **My answer:** On 1-core, the spinning thread burns CPU waiting; for 10 ns on multi-core, putting a thread to sleep and waking it adds way more latency than just spinning briefly.
- **Correct answer:** On a **1-core** CPU, the spinning thread hogs the *only* core so the lock-holder can't even run to release the lock until the next Timer Interrupt. On **multi-core** for a **10 ns** CS, sleeping + context switching costs **microseconds** (100×–1000× slower), so brief spinning wins.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Spin when `wait_time < 2 * context_switch_time` (multi-core only!).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q24 — Kernel Locks & Lock-Free Concurrency — Advanced
- **Date:** 2026-12-18
- **Why logged:** partial, flagged by me
- **Question:** (1) Why is Linux's Futex fast when uncontended? (2) In RCU, how can Readers read with zero locks while a Writer is updating?
- **My answer:** (1) Futex uses a user-space integer (no syscall when uncontended). (2) In RCU, when a writer updates, no reader or writer can enter.
- **Correct answer:** (1) Uncontended Futex acquires/releases purely in **User Space** via atomic `CAS` (**0 syscalls**), falling back to the kernel only on contention. (2) In **RCU**, Readers **NEVER wait** for a Writer! The Writer modifies a **new Copy** on the side while Readers read the untouched old version, then atomically swaps the pointer (**Update**) and frees the old copy after existing readers finish.
- **Why I got it wrong / key insight:** Confused **RCU** with a regular **Readers–Writers lock**—in RCU, Readers never block even during writes!
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q25 — Linux CFS & Real-Time Scheduling — Advanced
- **Date:** 2026-12-18
- **Why logged:** flagged by me
- **Question:** Container A has 100 threads and Container B has 1 thread on the same host. Why would A steal ~99% CPU under plain CFS, and how do `cgroups` fix it?
- **My answer:** CFS gives each thread equal CPU time, so 100 threads vs 1 gives A ~99%; `cgroups` group threads and enforce CPU quotas per group/container.
- **Correct answer:** Plain CFS schedules **per-thread**, so 100 threads get 100× the CPU of 1 thread. **`cgroups` (Control Groups)** group processes by container and enforce **group-level CPU/RAM quotas & shares**, keeping Container A from starving Container B.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* `cgroups` = resource isolation/quotas (CPU, RAM) for containers.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q26 — File System Internals & Crash Consistency — Advanced
- **Date:** 2026-12-18
- **Why logged:** wrong, flagged by me
- **Question:** What is the job of the Superblock vs. the Data Bitmap on an Ext4 file system?
- **My answer:** *(Didn't know)*
- **Correct answer:** **Superblock** = master metadata header for the whole file system (FS type, block size, total inodes/blocks, table offsets, clean/dirty mount flag). **Data Bitmap** = compact array of 1 bit per data block (`0 = free`, `1 = used`) so the OS can quickly find and allocate free blocks when writing files.
- **Why I got it wrong / key insight:** Superblock describes the **entire partition layout**; Data Bitmap tracks **which individual blocks are free vs. used**.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q27 — I/O Subsystem & Page Cache — Advanced
- **Date:** 2026-12-19
- **Why logged:** flagged by me
- **Question:** Why can a power cut 1s after `write()` returns `"OK"` lose data, which syscall fixes it, and what is the trade-off?
- **My answer:** `write()` only updates the OS Page Cache in RAM while disk is still old; `fsync()` flushes dirty pages and blocks until the disk confirms, trading speed for durability.
- **Correct answer:** `write()` only copies data to the **OS Page Cache (RAM)** (marking pages dirty) and returns immediately; the OS flushes to disk lazily later. **`fsync()`** blocks until dirty pages are physically persisted on SSD, trading write latency/throughput for **durability**.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* `write()` = in RAM Page Cache; `fsync()` = forced to physical disk.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q28 — I/O Subsystem & Page Cache — Advanced
- **Date:** 2026-12-19
- **Why logged:** flagged by me
- **Question:** Why is `sendfile()` so much faster than `read()` + `write()` when Nginx serves a 2 GB video file?
- **My answer:** `read()` + `write()` does 4 data copies (`SSD → kernel → user → socket → NIC`), whereas `sendfile()` sends directly from Page Cache to NIC, eliminating 2 CPU copies.
- **Correct answer:** Traditional `read()` + `write()` performs **4 mode switches** (`User ↔ Kernel` × 2) and **4 data transfers** (`2 DMA` + `2 wasted CPU copies` into User Space and back into Socket Buffer). **`sendfile()`** uses only **2 mode switches** (1 syscall) and **0 CPU copies**, streaming directly from Kernel Page Cache → NIC via DMA.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Zero-Copy (`sendfile`) = never touches User Space (0 CPU copies, fewer mode switches).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q29 — Virtualization & Containers — Advanced
- **Date:** 2026-12-19
- **Why logged:** flagged by me
- **Question:** (1) Why do cloud providers isolate untrusted customer workloads in VMs instead of shared-kernel containers? (2) Why can you run a Windows VM on Linux, while a Linux container needs a Linux kernel?
- **My answer:** (1) VMs give each customer their own isolated machine so they can't modify each other. (2) A VM abstracts hardware and brings its own Windows kernel, while a Linux container is just an isolated process relying on the host Linux kernel.
- **Correct answer:** (1) **Stronger security boundary:** each VM has its own **separate Guest OS kernel** enforced by CPU hardware (VT-x/AMD-V), so a kernel exploit inside VM A cannot compromise VM B or the host; in containers, all containers share **one Host Kernel** (a single kernel bug breaks isolation). (2) VMs virtualize hardware so *any* OS kernel can boot inside; containers make syscalls directly to the **Host Linux Kernel** (that's why Docker on Mac/Windows secretly runs a tiny Linux VM underneath!).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* VMs = hardware virtualization + separate kernels (strongest isolation); Containers = process isolation + shared kernel (fast/light).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q30 — Virtualization & Containers — Advanced
- **Date:** 2026-12-19
- **Why logged:** wrong
- **Question:** Difference between Type 1 (Bare-Metal) and Type 2 (Hosted) hypervisors, and which one do cloud data centers (AWS/GCP) use?
- **My answer:** Type 1 needs no guest OS and runs on bare hardware; Type 2 needs guest OS; cloud uses Type 2.
- **Correct answer:** **Type 1 (Bare-Metal)** runs directly on physical hardware with no **Host OS** (KVM, ESXi, Hyper-V) — **used by AWS/GCP/Azure** for speed & security. **Type 2 (Hosted)** runs as an app on top of a **Host OS** (VirtualBox on Windows/macOS). *(Both run **Guest OSes** inside VMs!)*
- **Why I got it wrong / key insight:** Mixed up **Host OS** vs **Guest OS**, and flipped which one clouds use (clouds always use **Type 1** bare-metal!).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q31 — OS Performance & Debugging — Advanced
- **Date:** 2026-12-19
- **Why logged:** flagged by me
- **Question:** Why does Linux allow `malloc` overcommit, what triggers the OOM Killer, and how does it pick & kill a process?
- **My answer:** `malloc` allocates virtual space (not physical frames) assuming apps won't use all of it; if actual usage exceeds physical RAM, OOM Killer scores processes via `oom_score` (RAM used) and sends `SIGKILL` to the biggest hog.
- **Correct answer:** Linux allows **memory overcommit** because `malloc()` only reserves **virtual** address space (physical frames are faulted in lazily on write). When actual touched memory exceeds **`Physical RAM + Swap`**, the kernel invokes the **OOM Killer** to avoid crashing, picks the process with the highest **`oom_score`** (primarily % of RAM used), and sends **`SIGKILL` (`kill -9`)** (logged in `dmesg`).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Overcommit works via lazy Demand Paging; OOM Killer = `oom_score` + `SIGKILL`.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*
