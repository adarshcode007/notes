# Operating Systems — Question Log

Total: 4 | 🔴 4 | 🟡 0 | 🟢 0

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
