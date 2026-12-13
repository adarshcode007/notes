# Operating Systems — Progress

- **Subject:** Operating Systems (OS)
- **Current Level:** Beginner
- **Current Topic:** 4. Threads & Concurrency Basics
- **Last Session Date:** 2026-12-13
- **Overall Completion:** 14% (3 / 21 topics)

---

## Roadmap

### Beginner — Vocabulary, mental models, "what & why"
> **Exit check:** Can explain each topic in own words; quiz score >= 70%

| # | Topic | Status | Quiz | Code demo | Notes |
|---|---|---|---|---|---|
| 1 | What is an Operating System? (Resource Manager, Kernel vs. User Space) | ✅ Done | 3/3 (100%) | — *(theory)* | [notes.md](notes.md#1-what-is-an-operating-system-beginner) |
| 2 | System Calls & Traps (User/Kernel Mode, Interrupts) | ✅ Done | 4/4 (100% retry) | — | [notes.md](notes.md#2-system-calls--traps-beginner) |
| 3 | Processes & PCB (Memory Layout, Process States) | ✅ Done | 2.5/3 (83%) | — | [notes.md](notes.md#3-processes--pcb-beginner) |
| 4 | Threads & Concurrency Basics (Process vs. Thread, Context Switch) | ⬜ Not started | — | — | — |
| 5 | CPU Scheduling Basics (FCFS, SJF, Round Robin, Metrics) | ⬜ Not started | — | — | — |
| 6 | Memory Basics (RAM vs. Disk, Contiguous Allocation, Fragmentation) | ⬜ Not started | — | — | — |
| 7 | File Systems & I/O Basics (Files, Directories, Inodes, Blocking I/O) | ⬜ Not started | — | — | — |

### Intermediate — "How" it works, trade-offs, standard problems
> **Exit check:** Can solve typical interview/exam problems; quiz score >= 75%

| # | Topic | Status | Quiz | Code demo | Notes |
|---|---|---|---|---|---|
| 1 | Process Creation & IPC (fork/exec/wait, Pipes, Shared Memory, Signals) | ⬜ Not started | — | — | — |
| 2 | Advanced CPU Scheduling (Priority, Starvation/Aging, MLFQ) | ⬜ Not started | — | — | — |
| 3 | Race Conditions & Critical Sections (Mutual Exclusion, Atomics/CAS) | ⬜ Not started | — | — | — |
| 4 | Synchronization Primitives (Mutex, Semaphore, CondVar, Classic Problems) | ⬜ Not started | — | — | — |
| 5 | Deadlocks (Coffman Conditions, Prevention, Banker's, Detection) | ⬜ Not started | — | — | — |
| 6 | Virtual Memory & Paging (MMU, Page Tables, Address Translation, TLB) | ⬜ Not started | — | — | — |
| 7 | Page Replacement & Thrashing (Page Faults, FIFO, LRU, Clock, Working Set) | ⬜ Not started | — | — | — |

### Advanced — Internals, edge cases, design decisions, real systems
> **Exit check:** Can reason about trade-offs and debug scenarios; quiz score >= 80%

| # | Topic | Status | Quiz | Code demo | Notes |
|---|---|---|---|---|---|
| 1 | Multi-Level Page Tables, Copy-on-Write & mmap | ⬜ Not started | — | — | — |
| 2 | Kernel Locks & Lock-Free Concurrency (Spinlocks, Priority Inversion, Futex, RCU) | ⬜ Not started | — | — | — |
| 3 | Linux CFS & Real-Time Scheduling (vruntime, RB-Tree, cgroups) | ⬜ Not started | — | — | — |
| 4 | File System Internals & Crash Consistency (Inodes, Journaling/WAL, SSDs) | ⬜ Not started | — | — | — |
| 5 | I/O Subsystem & Page Cache (DMA, Page Cache, fsync, Zero-Copy sendfile) | ⬜ Not started | — | — | — |
| 6 | Virtualization & Containers (Hypervisors, Namespaces, cgroups) | ⬜ Not started | — | — | — |
| 7 | OS Performance & Debugging (Syscall Tracing, vmstat, OOM Killer, Load Avg) | ⬜ Not started | — | — | — |

---

## Session Log
| Date | Topics Covered | Score | Next |
|---|---|---|---|
| 2026-12-13 | Setup OS folder and roadmap | — | Start Beginner #1: What is an Operating System? |
| 2026-12-13 | Beginner #1: What is an Operating System? | 3/3 (100%) | Beginner #2: System Calls & Traps |
| 2026-12-13 | Beginner #2: System Calls & Traps | 1.5/3 (50%) | Beginner #3: Processes & PCB (revise Q1–Q2 soon) |
| 2026-12-13 | Beginner #3: Processes & PCB | 2.5/3 (83%) | Beginner #4: Threads & Concurrency Basics |

---

## Weak Areas
- **Syscall mode-switch overhead & Timer Interrupt** (Q1–Q2) — crossing User↔Kernel mode is expensive (why buffering helps), and Timer Interrupts preempt infinite loops.
- **Process memory layout: Stack vs. Text** (Q4) — Stack = local vars/function calls; Text = compiled code.
