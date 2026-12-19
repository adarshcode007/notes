# Operating Systems — Progress

- **Subject:** Operating Systems (OS)
- **Current Level:** Completed (Beginner, Intermediate & Advanced)
- **Current Topic:** All 21 topics & Exit Quizzes passed!
- **Last Session Date:** 2026-12-19
- **Overall Completion:** 100% (21 / 21 topics)

---

## Roadmap

### Beginner — Vocabulary, mental models, "what & why"
> **Exit check:** Can explain each topic in own words; quiz score >= 70%

| # | Topic | Status | Quiz | Code demo | Notes |
|---|---|---|---|---|---|
| 1 | What is an Operating System? (Resource Manager, Kernel vs. User Space) | ✅ Done | 3/3 (100%) | — *(theory)* | [notes.md](notes.md#1-what-is-an-operating-system-beginner) |
| 2 | System Calls & Traps (User/Kernel Mode, Interrupts) | ✅ Done | 4/4 (100% retry) | — | [notes.md](notes.md#2-system-calls--traps-beginner) |
| 3 | Processes & PCB (Memory Layout, Process States) | ✅ Done | 2.5/3 (83%) | — | [notes.md](notes.md#3-processes--pcb-beginner) |
| 4 | Threads & Concurrency Basics (Process vs. Thread, Context Switch) | ✅ Done | 2/3 (67%) | — | [notes.md](notes.md#4-threads--concurrency-basics-beginner) |
| 5 | CPU Scheduling Basics (FCFS, SJF, Round Robin, Metrics) | ✅ Done | 3/3 (100%) | — | [notes.md](notes.md#5-cpu-scheduling-basics-beginner) |
| 6 | Memory Basics (RAM vs. Disk, Contiguous Allocation, Fragmentation) | ✅ Done | 3/3 (100%) | — | [notes.md](notes.md#6-memory-basics-beginner) |
| 7 | File Systems & I/O Basics (Files, Directories, Inodes, Blocking I/O) | ✅ Done | 2/3 (67%) | — | [notes.md](notes.md#7-file-systems--io-basics-beginner) |

### Intermediate — "How" it works, trade-offs, standard problems
> **Exit check:** Can solve typical interview/exam problems; quiz score >= 75%

| # | Topic | Status | Quiz | Code demo | Notes |
|---|---|---|---|---|---|
| 1 | Process Creation & IPC (fork/exec/wait, Pipes, Shared Memory, Signals) | ✅ Done | 2/3 (67%) | — | [notes.md](notes.md#8-process-creation--ipc-intermediate) |
| 2 | Advanced CPU Scheduling (Priority, Starvation/Aging, MLFQ) | ✅ Done | 2.5/3 (83%) | [09_mlfq_demo.py](code/09_mlfq_demo.py) | [notes.md](notes.md#9-advanced-cpu-scheduling-intermediate) |
| 3 | Race Conditions & Critical Sections (Mutual Exclusion, Atomics/CAS) | ✅ Done | 2.5/3 (83%) | — | [notes.md](notes.md#10-race-conditions--critical-sections-intermediate) |
| 4 | Synchronization Primitives (Mutex, Semaphore, CondVar, Classic Problems) | ✅ Done | 2/3 (67%) | — | [notes.md](notes.md#11-synchronization-primitives-intermediate) |
| 5 | Deadlocks (Coffman Conditions, Prevention, Banker's, Detection) | ✅ Done | 2.5/3 (83%) | — | [notes.md](notes.md#12-deadlocks-intermediate) |
| 6 | Virtual Memory & Paging (MMU, Page Tables, Address Translation, TLB) | ✅ Done | 2/3 (67%) | — | [notes.md](notes.md#13-virtual-memory--paging-intermediate) |
| 7 | Page Replacement & Thrashing (Page Faults, FIFO, LRU, Clock, Working Set) | ✅ Done | 2.5/3 (83%) | [14_page_replacement_belady.py](code/14_page_replacement_belady.py) | [notes.md](notes.md#14-page-replacement--thrashing-intermediate) |

### Advanced — Internals, edge cases, design decisions, real systems
> **Exit check:** Can reason about trade-offs and debug scenarios; quiz score >= 80%

| # | Topic | Status | Quiz | Code demo | Notes |
|---|---|---|---|---|---|
| 1 | Multi-Level Page Tables, Copy-on-Write & mmap | ✅ Done | 3/3 (100%) | — | [notes.md](notes.md#15-multi-level-page-tables-cow--mmap-advanced) |
| 2 | Kernel Locks & Lock-Free Concurrency (Spinlocks, Priority Inversion, Futex, RCU) | ✅ Done | 2.5/3 (83%) | — | [notes.md](notes.md#16-kernel-locks--lock-free-concurrency-advanced) |
| 3 | Linux CFS & Real-Time Scheduling (vruntime, RB-Tree, cgroups) | ✅ Done | 3/3 (100%) | — | [notes.md](notes.md#17-linux-cfs--real-time-scheduling-advanced) |
| 4 | File System Internals & Crash Consistency (Inodes, Journaling/WAL, SSDs) | ✅ Done | 2/3 (67%) | — | [notes.md](notes.md#18-file-system-internals--crash-consistency-advanced) |
| 5 | I/O Subsystem & Page Cache (DMA, Page Cache, fsync, Zero-Copy sendfile) | ✅ Done | 3/3 (100%) | — | [notes.md](notes.md#19-io-subsystem--page-cache-advanced) |
| 6 | Virtualization & Containers (Hypervisors, Namespaces, cgroups) | ✅ Done | 2/3 (67%) | — *(architecture)* | [notes.md](notes.md#20-virtualization--containers-advanced) |
| 7 | OS Performance & Debugging (Syscall Tracing, vmstat, OOM Killer, Load Avg) | ✅ Done | 3/3 (100%) | — | [notes.md](notes.md#21-os-performance--debugging-advanced) |

---

## Session Log
| Date | Topics Covered | Score | Next |
|---|---|---|---|
| 2026-12-13 | Setup OS folder and roadmap | — | Start Beginner #1: What is an Operating System? |
| 2026-12-13 | Beginner #1: What is an Operating System? | 3/3 (100%) | Beginner #2: System Calls & Traps |
| 2026-12-13 | Beginner #2: System Calls & Traps | 1.5/3 (50%) | Beginner #3: Processes & PCB (revise Q1–Q2 soon) |
| 2026-12-13 | Beginner #3: Processes & PCB | 2.5/3 (83%) | Beginner #4: Threads & Concurrency Basics |
| 2026-12-13 | Beginner #4: Threads & Concurrency Basics | 2/3 (67%) | Beginner #5: CPU Scheduling Basics |
| 2026-12-14 | Beginner #5: CPU Scheduling Basics | 3/3 (100%) | Beginner #6: Memory Basics |
| 2026-12-14 | Beginner #6: Memory Basics | 3/3 (100%) | Beginner #7: File Systems & I/O Basics |
| 2026-12-14 | Beginner #7: File Systems & I/O Basics | 2/3 (67%) | Take OS Beginner Exit Quiz (10 Qs, >= 70%) |
| 2026-12-14 | OS Beginner Exit Quiz (10 Qs) — PASSED | 10/10 (100%) | Start Intermediate #1: Process Creation & IPC |
| 2026-12-16 | Intermediate #1: Process Creation & IPC | 2/3 (67%) | Intermediate #2: Advanced CPU Scheduling |
| 2026-12-16 | Intermediate #2: Advanced CPU Scheduling | 2.5/3 (83%) | Intermediate #3: Race Conditions & Critical Sections |
| 2026-12-16 | Intermediate #3: Race Conditions & Critical Sections | 2.5/3 (83%) | Intermediate #4: Synchronization Primitives |
| 2026-12-16 | Intermediate #4: Synchronization Primitives | 2/3 (67%) | Intermediate #5: Deadlocks |
| 2026-12-17 | Intermediate #5: Deadlocks | 2.5/3 (83%) | Intermediate #6: Virtual Memory & Paging |
| 2026-12-17 | Intermediate #6: Virtual Memory & Paging | 2/3 (67%) | Intermediate #7: Page Replacement & Thrashing |
| 2026-12-17 | Intermediate #7: Page Replacement & Thrashing | 2.5/3 (83%) | Take OS Intermediate Exit Quiz (10 Qs, >= 75%) |
| 2026-12-17 | OS Intermediate Exit Quiz (10 Qs) — PASSED | 9.0/10 (90%) | Start Advanced #1: Multi-Level Page Tables, CoW & mmap |
| 2026-12-17 | Advanced #1: Multi-Level Page Tables, CoW & mmap | 3/3 (100%) | Advanced #2: Kernel Locks & Lock-Free Concurrency |
| 2026-12-18 | Advanced #2: Kernel Locks & Lock-Free Concurrency | 2.5/3 (83%) | Advanced #3: Linux CFS & Real-Time Scheduling |
| 2026-12-18 | Advanced #3: Linux CFS & Real-Time Scheduling | 3/3 (100%) | Advanced #4: File System Internals & Crash Consistency |
| 2026-12-18 | Advanced #4: File System Internals & Crash Consistency | 2/3 (67%) | Advanced #5: I/O Subsystem & Page Cache |
| 2026-12-19 | Advanced #5: I/O Subsystem & Page Cache | 3/3 (100%) | Advanced #6: Virtualization & Containers |
| 2026-12-19 | Advanced #6: Virtualization & Containers | 2/3 (67%) | Advanced #7: OS Performance & Debugging (Final Topic!) |
| 2026-12-19 | Advanced #7: OS Performance & Debugging | 3/3 (100%) | Take OS Advanced Exit Quiz (10 Qs, >= 80%) |
| 2026-12-19 | OS Advanced Exit Quiz (10 Qs) — PASSED | 10/10 (100%) | OS Roadmap Complete! Revise 🔴 questions or start next subject |

---

## Weak Areas
- **Syscall mode-switch overhead & Timer Interrupt** (Q1–Q2) — crossing User↔Kernel mode is expensive (why buffering helps), and Timer Interrupts preempt infinite loops.
- **Process memory layout: Stack vs. Text** (Q4) — Stack = local vars/function calls; Text = compiled code.
- **Thread private state** (Q5) — Threads share Text/Data/Heap/memory mappings, but each thread keeps its own private **Stack, Registers, and PC**.
- **Hard links & inode link count** (Q7) — Deleting one hard link decrements the link count; data stays until `link count == 0`.
- **`fork()` return values & concurrency** (Q8) — Returns `0` in child, `child_pid` in parent; execution order is non-deterministic.
- **Condition Variables & spinning under Mutex** (Q13) — `wait(cond, mutex)` atomically unlocks + sleeps; spinning while holding a Mutex deadlocks.
- **Lock Ordering breaks Circular Wait** (Q15) — Always acquire locks in the same global order (`A` before `B`).
- **Virtual-to-Physical translation math** (Q17) — `p = addr // size`, `d = addr % size`, `phys = (frame * size) + d`.
- **Counting cold-miss page faults** (Q18) — Initial empty-frame loads count as page faults too.
- **FIFO hit does not refresh age** (Q21) — Unlike LRU, a page hit in FIFO never changes queue order.
- **RCU vs. Readers–Writers lock** (Q24) — In RCU, Readers never block on a Writer because the Writer edits a separate copy and swaps the pointer atomically.
- **Superblock vs. Data Bitmap** (Q26) — Superblock = whole-partition master header; Data Bitmap = free/used bit per block.
- **Type 1 vs. Type 2 Hypervisors** (Q30) — Clouds use **Type 1** (bare-metal, no **Host OS**); Type 2 runs on a Host OS.
