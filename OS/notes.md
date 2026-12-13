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
