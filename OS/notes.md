# Operating Systems — Notes

*(Concise, exam/interview-ready notes added after each topic.)*


---

## 1. What is an Operating System? (Beginner)

- **Operating System (OS):** Software layer between **Applications** and **Hardware** (CPU, RAM, SSD, NIC).
- **Two Core Jobs:**
  1. **Abstraction:** Hides messy hardware behind clean interfaces (**Files** instead of raw disk blocks, **Processes** instead of raw CPU cores, **Virtual Memory** instead of raw RAM).
  2. **Resource Manager:** Fairly shares CPU, RAM, and I/O across competing apps and **isolates** them from each other.
- **User Space:** Where normal apps run (Chrome, Python, games). Restricted—no direct hardware or other-app memory access. A crash kills *only* that app.
- **Kernel Space (The Kernel):** Privileged core of the OS with full hardware access. A crash here (e.g., buggy driver) takes down the whole system (**BSOD / Kernel Panic**).

```
User Space:   [ Chrome ]  [ Python ]  [ Spotify ]   (Isolated; crash = app dies)
--------------------------------------------------------------------------------
Kernel Space: [      OS Kernel & Device Drivers      ] (Privileged; crash = BSOD)
--------------------------------------------------------------------------------
Hardware:     [   CPU   |   RAM   |   SSD   |   NIC  ]
```

- **Common mistakes:** Confusing **OS Abstraction** (hiding hardware from *apps*) with a **UI** (hiding complexity from *humans*).
- **Interview/exam one-liner:** *"An OS acts as an abstraction layer and resource manager, isolating untrusted user-space apps from privileged kernel-space hardware access."*

---

## 2. System Calls & Traps (Beginner)

- **User Mode vs. Kernel Mode:** Enforced by a hardware CPU **mode bit** (Ring 3 vs. Ring 0). User Mode blocks privileged hardware instructions.
- **System Call (`syscall`):** The safe "teller window" for User Mode apps to ask the Kernel for hardware/OS services (`open()`, `read()`, `write()`, `fork()`, `socket()`).
- **How a Trap Works:** App puts syscall # & args in registers → executes `syscall` trap → CPU flips to **Kernel Mode** and jumps to a **fixed, OS-controlled entry point** → kernel saves CPU state, validates args/permissions, runs, flips back to **User Mode**.
- **Syscall Cost & Buffering:** Every syscall pays a User ↔ Kernel **mode-switch overhead** (hundreds/thousands of CPU cycles, 10×–100× slower than a normal function call). Buffering in User Space batches many small writes into 1 `write()` syscall.
- **Traps vs. Hardware Interrupts:**
  - **Trap / Syscall:** Triggered by **software** (synchronous).
  - **Hardware Interrupt:** Triggered by **external hardware** (asynchronous — key press, disk done, **Timer Interrupt**).
- **Timer Interrupt:** Fires every few milliseconds, forcibly taking the CPU from a greedy `while True` loop back to the OS Scheduler.

- **Common mistakes:** Thinking a `syscall` is as cheap as a regular function call (mode switches are expensive), or thinking apps can jump to arbitrary kernel addresses.
- **Interview/exam one-liner:** *"System calls use a hardware trap to jump to a fixed kernel entry point (paying a mode-switch cost), while hardware timer interrupts ensure the OS can always preempt CPU-hogging apps."*

---

## 3. Processes & PCB (Beginner)

- **Program vs. Process:** Program = passive code on disk; Process = active running instance in RAM (2 Chrome windows = 1 program, 2 processes).
- **Memory Layout (Low → High addresses):**
  - **Text:** Compiled code instructions (read-only).
  - **Data:** Global & static variables.
  - **Heap:** Dynamic memory (`malloc`, `new`, Python objects) — grows **up**.
  - **Stack:** Function call frames & local variables — grows **down**.
- **PCB (Process Control Block):** Kernel data structure storing a process's "bookmark": **PID**, **Process State**, **Program Counter** (next instruction), **CPU Registers**, **Memory pointers**, and **Open Files**.
- **5 Process States:** `New` → `Ready` (waiting for CPU) → `Running` (on CPU) → `Waiting/Blocked` (sleeping for I/O) → `Terminated`.
- **Key Transitions:** `Running → Ready` (Timer Interrupt / preemption); `Running → Waiting` (I/O request like `read()`); `Waiting → Ready` (I/O finishes — waits in Ready queue again).

- **Common mistakes:** Swapping **Stack** (local vars/function calls) with **Text** (code instructions), or thinking `Waiting → Running` happens directly when I/O finishes (it goes `Waiting → Ready`).
- **Interview/exam one-liner:** *"A process is a running program with its own Text/Data/Heap/Stack memory and a kernel PCB storing its PID, state, program counter, and registers so the OS can pause and resume it."*

---

## 4. Threads & Concurrency Basics (Beginner)

- **Thread:** Smallest unit of CPU execution inside a process ("two chefs in one kitchen" vs. two processes = "two separate kitchens").
- **Shared across threads in 1 process:** **Text** (code), **Data** (globals), **Heap**, **Open Files**, and **Memory mappings**.
- **Private per thread:** **Stack** (local vars & function calls), **CPU Registers**, and **Program Counter (PC)**.
- **Why Thread Context Switches Are Faster:** Switching threads only swaps a few registers + Stack/PC; switching processes also forces the CPU to swap **memory mappings** (address space / page tables).
- **Trade-off (Chrome example):** Threads are lighter and share data easily, but 1 crashed thread kills the whole process and threads have zero memory isolation. Chrome uses **separate processes** per tab for **security + fault isolation**.

- **Common mistakes:** Thinking threads share their **Stack** or **Registers** (they don't—each thread has its own private Stack, Registers, and PC; they share Text, Data, Heap, and Open Files).
- **Interview/exam one-liner:** *"Threads inside a process share code, heap, globals, and memory mappings while keeping private stacks and registers—making context switches fast, at the cost of shared crash/security risk."*

---

## 5. CPU Scheduling Basics (Beginner)

- **Non-Preemptive vs. Preemptive:** Non-preemptive runs until finish or I/O block; Preemptive can pause a running process via **Timer Interrupt**.
- **Key Formulas:**
  - **Turnaround Time** = `Completion Time - Arrival Time`
  - **Waiting Time** = `Turnaround Time - Burst Time`
  - **Response Time** = `First Run Time - Arrival Time` (key for interactive UIs)
- **FCFS (First-Come, First-Served):** Non-preemptive FIFO. Simple, no starvation, but suffers from **Convoy Effect** (one huge job stalls many short jobs behind it).
- **SJF (Shortest Job First):** Picks shortest burst (preemptive version = **SRTF**). Achieves **minimum possible average waiting time**, but long jobs can **starve** and OS must estimate burst lengths.
- **Round Robin (RR):** Preemptive; gives each process a **Time Quantum (`q`)** in rotation. Zero starvation & great Response Time.
  - `q` too small → excessive context-switching overhead.
  - `q` too large → degenerates into FCFS (Convoy Effect).

- **Common mistakes:** Forgetting to subtract `Arrival Time` in Turnaround Time (`Completion - Arrival`, not just `Completion`).
- **Interview/exam one-liner:** *"FCFS risks the Convoy Effect, SJF minimizes average waiting time at the cost of potential starvation, and Round Robin guarantees fairness using a time quantum `q`."*

---

## 6. Memory Basics (Beginner)

- **RAM vs. Disk:** RAM = fast (ns), volatile, smaller (GBs), where CPU fetches instructions. SSD/Disk = slower (μs–ms), non-volatile, huge (TBs).
- **Contiguous Allocation:** Each process gets one unbroken block of physical RAM, protected by hardware **`Base` + `Limit`** registers (out-of-bounds access traps → OS kills process).
- **Allocation Strategies:**
  - **First-Fit:** First hole big enough (usually fastest in practice).
  - **Best-Fit:** Smallest hole that fits (leaves tiny unusable slivers).
  - **Worst-Fit:** Largest hole. *Why it exists:* Best-Fit can leave tiny unusable slivers (e.g., `200 - 180 = 20 MB`), whereas Worst-Fit leaves a *large, still-usable* hole (`500 - 180 = 320 MB`), though it hurts if a giant process arrives later.
- **External Fragmentation:** Total free RAM is enough, but chopped into scattered small holes between processes (happens with variable-size contiguous blocks).
- **Internal Fragmentation:** Unused space wasted *inside* a process's own allocated fixed-size block.

- **Common mistakes:** Mixing up **External** (scattered holes *between* blocks) and **Internal** (wasted space *inside* a block).
- **Interview/exam one-liner:** *"Contiguous memory allocation uses Base/Limit registers for protection and suffers from External Fragmentation (scattered free holes), whereas fixed-size blocks suffer from Internal Fragmentation (unused space inside a block)."*

---

## 7. File Systems & I/O Basics (Beginner)

- **File:** Abstraction over scattered 4 KB disk blocks.
- **Inode (Index Node):** File's metadata ID card (size, owner, permissions, timestamps, **link count**, and pointers to disk blocks). **Does NOT store the filename.**
- **Directory:** Lookup table mapping **`Filename → Inode #`**. Renaming is instant because only the directory text changes.
- **Hard Links & Deleting (`unlink`):** Multiple filenames pointing to the same inode (`link count = 2`). Deleting one name only removes its directory entry and decrements `link count`; data blocks are freed **only when `link count == 0`** (and no process has it open).
- **File Descriptors (FDs):** Small integers in a process's PCB (`0=stdin`, `1=stdout`, `2=stderr`, `3+=open files/sockets`).
- **Blocking vs. Non-Blocking I/O:** Blocking `read()` moves process `Running → Waiting` (freeing CPU); Non-blocking `read()` returns immediately (`EWOULDBLOCK` if not ready).

- **Common mistakes:** Thinking deleting one hard link erases the file's data for other hard links (data stays until `link count == 0`), or thinking filenames are stored inside the inode.
- **Interview/exam one-liner:** *"Directories map filenames to inodes (which hold metadata and block pointers), and a file's disk blocks are only freed when its hard-link count drops to zero."*

---

## 8. Process Creation & IPC (Intermediate)

- **Unix `fork()` → `exec()` → `wait()`:**
  - **`fork()`:** Clones the parent into a child. Called **once**, returns **twice**: `0` in **Child**, `child_pid (> 0)` in **Parent**. Execution order afterward is decided by the OS Scheduler (non-deterministic!).
  - **`exec()`:** Replaces child's memory (Text/Data/Heap/Stack) with a brand-new program (same PID, new program). *(Windows uses `CreateProcess()`.)*
  - **`wait()`:** Parent pauses to collect child's exit code.
- **Zombie vs. Orphan:**
  - **Zombie:** Child exited, Parent hasn't called `wait()` yet → PCB lingers holding exit status.
  - **Orphan:** Parent died before Child → OS (`init` / PID 1) adopts the child.
- **IPC (Inter-Process Communication):**
  - **Pipe (`ls | grep`):** 1-way stream through Kernel RAM; slower because Kernel copies bytes twice (`P1 → Kernel → P2`).
  - **Message Queue:** Discrete messages in Kernel RAM (preserves boundaries/priorities).
  - **Shared Memory:** Maps the **same physical RAM pages** into both processes. **Fastest IPC** (zero kernel copying after setup), but requires **locks/synchronization** to prevent race conditions.
  - **Signals (`SIGINT`, `SIGKILL`, `SIGSEGV`):** Tiny async notifications for control/alerts, not data transfer.

- **Common mistakes:** Thinking `fork()` returns `0` to the Parent (it returns `0` to the **Child** and `child_pid` to the **Parent**), or confusing **Zombie** (dead child waiting for `wait()`) with **Orphan** (live child whose parent died).
- **Interview/exam one-liner:** *"`fork()` clones a process (returning `0` to child, `child_pid` to parent), `exec()` swaps its program, `wait()` reaps zombies, and Shared Memory is the fastest IPC because it avoids kernel copying (at the cost of needing locks)."*

---

## 9. Advanced CPU Scheduling (Intermediate)

- **Priority Scheduling & Starvation:** Higher-priority jobs run first; low-priority jobs risk **starvation**. Fixed by **Aging** (gradually raising priority the longer a job waits).
- **MLFQ (Multi-Level Feedback Queue):** Learns which jobs are interactive vs. CPU-heavy *without* knowing burst times in advance:
  1. Run highest non-empty queue (Round Robin within same queue). Jobs in `Q1` run directly from `Q1` whenever `Q3`/`Q2` are empty/waiting!
  2. New jobs start at the top (`Q3`, small quantum).
  3. **CPU hogs sink:** Using the full quantum without blocking for I/O demotes the job (`Q3 → Q2 → Q1`).
  4. **I/O jobs stay high:** Yielding early for I/O keeps the job in `Q3`.
  5. **Periodic Priority Boost:** Every `S` seconds, move all jobs back to `Q3` → prevents **starvation** and adapts if a job's **behavior changes**.
- **Processor Affinity (Multi-Core):** Keeps a thread on the same CPU core so its **L1/L2 cache** and **TLB** stay warm (avoids cold cache misses).

- **Common mistakes:** Thinking a `Q1` job must be moved up to `Q3` to run (it runs straight from `Q1` whenever higher queues are empty/sleeping), or forgetting the second reason for periodic boost (behavior changes).
- **Code demo:** [09_mlfq_demo.py](file:///d:/Notes/CoreCS/OS/code/09_mlfq_demo.py)
- **Interview/exam one-liner:** *"MLFQ approximates SJF without knowing future bursts by keeping I/O-bound jobs in high-priority queues, demoting CPU hogs, and using periodic boosts to prevent starvation; Processor Affinity keeps core caches warm."*

---

## 10. Race Conditions & Critical Sections (Intermediate)

- **Why `count += 1` Fails:** It is 3 separate CPU instructions (`LOAD → ADD → STORE`). A context switch between `LOAD` and `STORE` lets two threads overwrite each other (**lost update**).
- **Race Condition:** Bug where the final output depends on unpredictable thread/process scheduling timing.
- **Critical Section (CS):** Code block accessing shared mutable data.
- **3 Requirements for a Safe CS:**
  1. **Mutual Exclusion:** At most 1 thread in CS at a time.
  2. **Progress:** If CS is empty, a waiting thread is allowed to enter (no deadlock).
  3. **Bounded Waiting:** No thread starves forever while others keep entering.
- **Why Plain Software Flags Fail:** `while locked: pass; locked = True` is non-atomic—two threads can both read `locked == False` before either sets `True`.
- **Hardware Atomics (`CAS` — Compare-and-Swap):** `CAS(addr, expected, new)` checks and updates in **1 indivisible CPU step**; losing threads see `false` and retry. Foundation for Mutexes and Semaphores.

- **Common mistakes:** Assuming a single line of high-level code (`count += 1`) is atomic (it isn't!), or trying to build a lock out of plain boolean reads/writes.
- **Interview/exam one-liner:** *"A race condition happens when non-atomic read-modify-write steps interleave; hardware atomics like `CAS` provide an indivisible check-and-set to guarantee Mutual Exclusion, Progress, and Bounded Waiting."*

---

## 11. Synchronization Primitives (Intermediate)

- **Mutex (Mutual Exclusion):** Binary lock with **ownership**—only the thread that locked it can unlock it. Waiting threads sleep.
- **Semaphore (`S = N`):** Counter (`wait()`/`P` decrements & sleeps if `0`; `signal()`/`V` increments & wakes). **No ownership**—any thread can `signal()`. Used for capacity limits (`N` slots) or signaling (`S=0`).
- **Condition Variable (CondVar):** Paired with a Mutex. `wait(cond, mutex)` **atomically unlocks the Mutex and sleeps** until `signal()` / `broadcast()` wakes it, then re-acquires the Mutex. *(Never busy-wait while holding a Mutex — that deadlocks!)*
- **Producer–Consumer (Bounded Buffer):** Producers wait if full, Consumers wait if empty. Solved with 1 Mutex + 2 Semaphores (`empty=N, full=0`) or Mutex + CondVars (`not_full`, `not_empty`).
- **Readers–Writers:** Multiple **Readers** allowed concurrently (reads don't mutate); **Writer** requires exclusive access (0 readers, 0 other writers). Watch out for **writer starvation** if new readers keep jumping ahead.

- **Common mistakes:** Busy-waiting (`while empty: pass`) while holding a Mutex (instant deadlock!), or thinking any thread can unlock someone else's Mutex (only **Semaphores** lack ownership).
- **Interview/exam one-liner:** *"Mutexes enforce single-thread ownership, Semaphores count resources without ownership, and Condition Variables atomically release a mutex and sleep until a state change."*

---

## 12. Deadlocks (Intermediate)

- **4 Coffman Conditions (ALL 4 must hold simultaneously for Deadlock):**
  1. **Mutual Exclusion** (resource is non-shareable)
  2. **Hold and Wait** (holding ≥1 resource while waiting for another)
  3. **No Preemption** (resources can't be forcibly taken away)
  4. **Circular Wait** (closed cycle: `T1 → T2 → T1`)
- **4 Handling Strategies:**
  1. **Prevention:** Break any 1 Coffman condition. Most practical: **Lock Ordering** (acquire locks in the same global order, e.g., `A` before `B`) breaks **Circular Wait**.
  2. **Avoidance (Banker's Algorithm):** Only grant a request if a **Safe State** sequence exists where every process can still finish (needs max future needs upfront).
  3. **Detection & Recovery:** Check **Wait-For Graph** for a cycle; kill/rollback one victim. Used in **DBMS** transaction row locks.
  4. **Ignore ("Ostrich Algorithm"):** Avoids CPU overhead on every lock; used by **Linux & Windows** for user-space app deadlocks.

- **Common mistakes:** Confusing **Hold and Wait** with **Circular Wait** when two threads lock `A→B` and `B→A` (the 1-line fix—**Lock Ordering**—specifically breaks **Circular Wait**).
- **Interview/exam one-liner:** *"Deadlock requires all 4 Coffman conditions (Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait); Lock Ordering prevents it by breaking Circular Wait, Banker's avoids it via Safe States, DBMSes detect cycles, and OSes mostly ignore app deadlocks."*

---

## 13. Virtual Memory & Paging (Intermediate)

- **Virtual Memory:** Every process gets its own private, contiguous address space starting at `0`, isolating processes from each other.
- **Paging (Pages & Frames):** Virtual memory is split into fixed **Pages** (e.g., 4 KB); physical RAM is split into matching **Frames** (4 KB). Any page can sit in any free frame → **0 External Fragmentation** (only tiny Internal Fragmentation in the last page).
- **MMU & Address Translation:**
  - `Page # (p) = Virtual_Addr // Page_Size`
  - `Offset (d) = Virtual_Addr % Page_Size` *(never changes!)*
  - Look up `Page # → Frame #` in the process's **Page Table** (in RAM).
  - `Physical_Addr = (Frame # × Page_Size) + Offset`
- **TLB (Translation Lookaside Buffer):** Ultra-fast hardware cache inside the CPU/MMU storing recent `Page # → Frame #` mappings.
  - **TLB Hit (~99%):** 0 extra RAM reads. **TLB Miss:** walks Page Table in RAM (2 RAM reads total) and caches it.
  - **Context Switch:** Switching **Processes** invalidates/tags TLB entries (new Page Table); switching **Threads** in the same process keeps the TLB warm.

- **Common mistakes:** Changing the **Offset** during translation (Offset stays identical!), or thinking Paging suffers from External Fragmentation (it eliminates it completely).
- **Interview/exam one-liner:** *"Paging splits virtual memory into Pages and RAM into Frames to eliminate External Fragmentation, using the MMU's Page Table and a fast hardware TLB cache for `Virtual → Physical` translation."*

---

## 14. Page Replacement & Thrashing (Intermediate)

- **Demand Paging & Page Fault:** Load a 4 KB page from disk only when touched (`Present = 0` traps → OS pauses app, loads page from SSD/swap, sets `Present = 1`, restarts instruction).
- **Page Replacement Algorithms:**
  - **Optimal (OPT):** Evicts page unused longest in the future (benchmark only).
  - **FIFO:** Evicts oldest loaded page; suffers **Belady's Anomaly** (more RAM frames can cause *more* page faults!).
  - **LRU:** Evicts least recently used; exact tracking per memory read is too expensive for hardware.
  - **Clock (Second-Chance):** Circular scan using 1 hardware **`Ref` bit** (`1` → clear to `0` & skip; `0` → evict). Cheap LRU approximation used in real OSes.
- **Working Set & Thrashing:** When `sum(Working Sets) > Physical RAM`, loading one process's page evicts another's needed page → **Disk ~100%, CPU utilization collapses**. Recovery: suspend processes (reduce multiprogramming) or run **OOM Killer**.

- **Common mistakes:** Forgetting to count initial empty-frame loads as page faults, or thinking Clock needs timestamps (it only needs 1 `Ref` bit!).
- **Code demo:** [14_page_replacement_belady.py](file:///d:/Notes/CoreCS/OS/code/14_page_replacement_belady.py)
- **Interview/exam one-liner:** *"Demand paging faults in missing pages on demand; real OSes approximate LRU with the Clock algorithm (`Ref` bit) to avoid FIFO's Belady's Anomaly, and recover from Thrashing (`Working Set > RAM`) by suspending processes."*

---

## 15. Multi-Level Page Tables, Copy-on-Write & `mmap` (Advanced)

- **Multi-Level Page Tables (x86-64: 4 levels):** Flat page tables on 64-bit (`48-bit` virtual space) would take **512 GB per process**. A 4-level sparse tree (`PML4 → PDPT → PD → PT`) leaves unused regions as `NULL` pointers, saving huge RAM.
  - *Trade-off:* A **TLB Miss** costs 4 RAM reads instead of 1 (making TLB hits even more critical).
- **Copy-on-Write (`CoW`):** On `fork()`, Parent & Child share the exact same physical frames marked **Read-Only** (0 data copied!). The first write triggers a Page Fault → Kernel copies *only* that 1 `4 KB` page into a fresh writable frame.
- **`mmap` (Memory-Mapped Files):** Maps a file (or shared memory) directly into Virtual Address Space:
  - Avoids `read()`/`write()` Kernel↔User buffer copies and loads pages on demand.
  - Lets 50 processes share **1 physical RAM copy** of shared libraries like `libc` (read-only).

- **Common mistakes:** Thinking `fork()` copies all of a process's RAM upfront (it uses **CoW**!), or forgetting that 4-level page tables make **TLB misses** 4× more expensive in RAM walks.
- **Interview/exam one-liner:** *"64-bit OSes use 4-level sparse page tables to avoid 512 GB tables per process, Copy-on-Write to make `fork()` instant, and `mmap` to map files and shared libraries directly into virtual memory without extra buffer copies."*

---

## 16. Kernel Locks & Lock-Free Concurrency (Advanced)

- **Spinlock vs. Blocking Mutex:**
  - **Spinlock:** Spins in a `CAS` loop without sleeping. Good for **multi-core + ultra-short CS** (< context-switch time) or inside **interrupt handlers** (where sleeping is illegal). Disastrous on **1-core** CPUs (hogs the only core!).
  - **Blocking Mutex:** Sleeps (`Running → Waiting`) when busy; good for longer CS.
- **Futex (Fast Userspace Mutex):** Uncontended lock = 1 atomic `CAS` on a User Space integer (**0 syscalls!**). Only calls `futex()` syscall to sleep on contention.
- **Priority Inversion & Inheritance:** High-priority `H` waits on lock held by Low `L`, while Medium `M` keeps preempting `L` → `H` starves behind `M`. Fixed by **Priority Inheritance** (temporarily boost `L`'s priority to `H`'s until `L` unlocks).
- **RCU (Read-Copy-Update):** Readers take **ZERO locks and NEVER wait** even during writes. Writer modifies a **Copy** on the side, atomically swaps the pointer (**Update**), and frees the old copy after pre-existing readers finish.

- **Common mistakes:** Confusing **RCU** with a Readers–Writers lock (in RCU, readers never block on a writer!), or using a Spinlock on a 1-core CPU.
- **Interview/exam one-liner:** *"Spinlocks avoid sleep overhead for tiny multi-core critical sections, Futexes skip syscalls unless contended, Priority Inheritance prevents medium-priority starvation, and RCU lets readers run lock-free by updating copies atomically."*

---

## 17. Linux CFS & Real-Time Scheduling (Advanced)

- **CFS (`vruntime`):** Tracks virtual CPU time used by each runnable task; always picks the task with the **smallest `vruntime`**.
- **Why I/O apps stay responsive:** Sleeping tasks don't accumulate `vruntime`, so when an I/O app wakes up, its `vruntime` is smallest and it preempts CPU hogs immediately.
- **Red-Black Tree:** Self-balancing BST sorted by `vruntime` → **O(1)** cached leftmost pick, **O(log N)** insert/update.
- **`nice` (`-20` highest to `+19` lowest, default `0`):** High-priority (`-20`) tasks' `vruntime` ticks **slower**, giving them more real CPU time.
- **Real-Time (`SCHED_FIFO`, `SCHED_RR`):** Always preempt normal CFS tasks.
- **`cgroups` (Control Groups):** Prevents 100 threads in Container A from stealing 99% CPU from 1 thread in Container B by enforcing **group-level CPU & RAM quotas**.

- **Common mistakes:** Thinking a lower `nice` value means lower priority (`-20` is **highest**, `+19` is lowest!), or thinking `vruntime` increases while a process is sleeping.
- **Interview/exam one-liner:** *"Linux CFS picks the leftmost (lowest `vruntime`) task from a Red-Black Tree in O(1), scales `vruntime` speed via `nice`, and uses `cgroups` to enforce CPU/RAM quotas across containers."*

---

## 18. File System Internals & Crash Consistency (Advanced)

- **Ext4 On-Disk Layout:** `[ Superblock | Inode Bitmap | Data Bitmap | Inode Table | Data Blocks ]`.
  - **Superblock:** Master FS metadata (FS type, block size, total inodes/blocks, table offsets, clean/dirty flag).
  - **Bitmaps:** `1` bit per inode/block (`0 = free`, `1 = used`) for fast allocation.
- **Crash Consistency & Journaling (WAL):** Updating a file writes Data Block + Data Bitmap + Inode. A power cut mid-update leaves garbage pointers or leaked blocks.
  - **Journaling (WAL):** Write changes to sequential **Journal** + **Commit** record first, then **Checkpoint** to Bitmap & Inode. On crash reboot, replay committed journal entries in ~1s instead of scanning the whole disk (`fsck`).
- **SSDs & FTL (Flash Translation Layer):** NAND flash can't overwrite 4 KB pages in place (must erase ~256 KB blocks, limited erase cycles).
  - **Out-of-Place Writes:** Write to a fresh page, mark old page stale, update FTL map.
  - **Wear Leveling:** Spreads writes evenly across blocks.
  - **TRIM:** OS notifies SSD of deleted files so it can pre-erase blocks in the background.

- **Common mistakes:** Confusing the **Superblock** (whole-partition metadata) with an **Inode** (single-file metadata), or thinking SSDs overwrite pages in place like HDDs.
- **Interview/exam one-liner:** *"Ext4 tracks free blocks via Bitmaps and uses WAL Journaling for fast crash recovery, while SSDs use an FTL for out-of-place writes, wear leveling, and TRIM."*

---

## 19. I/O Subsystem & Page Cache (Advanced)

- **DMA (Direct Memory Access):** Device controllers (SSD, NIC) copy data straight to/from RAM without CPU intervention, firing **1 interrupt** when done—freeing the CPU for other work.
- **OS Page Cache:** Uses spare RAM to cache disk blocks (2nd read hits RAM 100× faster).
- **`write()` vs. `fsync()`:** `write()` only updates the Page Cache in RAM (marks page *dirty*) and returns immediately. **`fsync()`** blocks until dirty pages are physically persisted to SSD—trading write speed for **durability**.
- **Zero-Copy (`sendfile()`):**
  - `read()` + `write()` = 4 mode switches + 2 wasted CPU copies through User Space.
  - `sendfile()` = 2 mode switches + **0 CPU copies** (Kernel Page Cache → NIC directly via DMA). Powers Nginx & Kafka.

- **Common mistakes:** Assuming `write()` returning `0` means data is safely on physical disk (it's only in RAM Page Cache until `fsync()`), or thinking Zero-Copy bypasses DMA (it still uses DMA, just skips CPU copies through User Space!).
- **Interview/exam one-liner:** *"DMA frees the CPU from copying device bytes, Page Cache speeds up reads while requiring `fsync()` for write durability, and `sendfile()` achieves zero-copy networking by streaming straight from Page Cache to NIC."*

---

## 20. Virtualization & Containers (Advanced)

- **Virtual Machines (Hypervisors + VT-x/AMD-V):** Virtualize hardware so each VM boots its own **Guest OS Kernel**.
  - **Type 1 (Bare-Metal):** Runs directly on physical hardware (no **Host OS** — KVM, ESXi, Hyper-V). Used by **AWS/GCP/Azure**.
  - **Type 2 (Hosted):** Runs as an app on top of a **Host OS** (VirtualBox on Windows/Mac).
- **Containers (Docker):** Just isolated Linux processes sharing **1 Host Linux Kernel** (no Guest Kernel → boots in ms, MBs of RAM):
  1. **Namespaces ("What you see"):** Private PIDs (`PID 1`), Network (`127.0.0.1`/IP), Mounts/FS, Hostname.
  2. **`cgroups` ("How much you use"):** Caps CPU, RAM, and Disk I/O per container.
- **Security Trade-off:** VMs have hardware-enforced separate kernels (strongest multi-tenant isolation); containers share one kernel (a kernel bug breaks isolation).

- **Common mistakes:** Saying clouds use Type 2 hypervisors (they use **Type 1** bare-metal!), or confusing **Host OS** (absent in Type 1) with **Guest OS** (what runs inside the VM).
- **Interview/exam one-liner:** *"Type 1 hypervisors (used in clouds) virtualize hardware with separate Guest Kernels per VM, while Containers share the Host Linux Kernel using Namespaces for isolation and `cgroups` for resource limits."*

---

## 21. OS Performance & Debugging (Advanced)

- **Load Average vs. CPU %:** Load Average counts **Runnable (Ready/Running)** processes **plus** processes in **Uninterruptible Sleep (`D` state — waiting on Disk/NFS I/O)**.
  - High Load (`28.5`) + Low CPU (`6%`) + High `iowait` (`90%`) = **Disk/I/O bottleneck**, not CPU!
- **Triage Tools:**
  - **`top` / `htop`:** CPU %, RAM (`RES`), Load Avg, process states (`R`, `S`, `D` disk-wait, `Z` zombie).
  - **`vmstat 1`:** Context switches (`cs`), **swap in/out (`si`/`so` — spikes during Thrashing!)**, `iowait` (`wa`).
  - **`strace -p <PID>`:** Live trace of every **system call** (`read`, `futex`, `connect`)—reveals what a hung process is blocked on.
- **Memory Overcommit & OOM Killer:** `malloc()` only reserves **virtual** address space (physical frames are faulted in lazily). When touched memory exceeds **`RAM + Swap`**, the **OOM Killer** scores processes (`oom_score` based on RAM used) and sends **`SIGKILL` (`kill -9`)** to the biggest hog.

- **Common mistakes:** Assuming high **Load Average** always means 100% CPU usage (it also counts `D`-state disk waits!), or thinking `malloc()` immediately consumes physical RAM.
- **Interview/exam one-liner:** *"Load Average includes both runnable and `D`-state disk-wait processes; `strace` traces hung syscalls, `vmstat` catches Thrashing via `si`/`so`, and the OOM Killer sends `SIGKILL` to the highest `oom_score` process when overcommitted RAM+Swap runs out."*
