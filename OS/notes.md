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
