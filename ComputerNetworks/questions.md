# Computer Networks — Question Log

Total: 34 | 🔴 34 | 🟡 0 | 🟢 0

---

### Q1 — What is a Computer Network? — Beginner
- **Date:** 2026-12-09
- **Why logged:** partial, flagged by me
- **Question:** When you open YouTube on your laptop at home, which part is the LAN, which part is the WAN, and what are two nodes and two links involved?
- **My answer:** When the Wi-Fi sends our request to the ISP and it forwards to the YouTube data center, this comes under WAN; when the data arrives to our Wi-Fi, this is LAN.
- **Correct answer:** **LAN** = your home network connecting your devices (laptop, phone, TV) to your home router (both sending and receiving). **WAN** = the ISP and wider Internet connecting your home router to YouTube's data center. **Nodes** = laptop, home router, YouTube server. **Links** = Wi-Fi radio waves (laptop ↔ router), fiber/coax cable (router ↔ ISP ↔ data center).
- **Why I got it wrong / key insight:** LAN vs WAN is about *where* the network spans (local home/office vs across cities/ISPs), not the direction of traffic (sending vs receiving). Also missed naming the nodes and links explicitly.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q2 — What is a Computer Network? — Beginner
- **Date:** 2026-12-09
- **Why logged:** flagged by me
- **Question:** Suppose a fiber cable between two cities gets cut while you're watching a video. Why does a packet-switched network handle this better than a circuit-switched one?
- **My answer:** In a circuit-switched network, once the connection is broken, the connection drops and we have to establish a new connection from the beginning. In packet switching, packets find another available route to reach the destination (maybe with some delay, but they still reach it).
- **Correct answer:** Because circuit switching reserves one fixed physical path, a cut link kills the entire session. In packet switching, each packet is routed independently, so routers can dynamically send packets along an alternate path around the broken link (with possible extra delay/retransmission, but no total session reset).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Key takeaway: independent per-packet routing gives packet-switched networks built-in fault tolerance.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q3 — Network Devices & Topologies — Beginner
- **Date:** 2026-12-09
- **Why logged:** flagged by me
- **Question:** Suppose 4 computers are plugged into a Switch in your room and can share files with each other. Why can't the Switch alone load google.com, and what device do you need?
- **My answer:** Because google.com servers are in their own data centers (WAN), whereas a switch can only connect nodes within a LAN; to send and receive information across a WAN we need a router.
- **Correct answer:** A switch only forwards frames between devices inside one local network (LAN) using MAC addresses. Reaching `google.com` requires crossing into external networks (WAN), so you need a **router** to connect your LAN to the ISP/Internet and forward packets using IP addresses.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Key takeaway: Switches connect devices *within* a LAN; Routers connect *different* networks together.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q4 — Network Devices & Topologies — Beginner
- **Date:** 2026-12-09
- **Why logged:** flagged by me
- **Question:** What does a NIC do, what is its permanent hardware ID called, and which 3 devices are combined inside a home "Wi-Fi router"?
- **My answer:** NIC sends and receives data to connect the computer to the network; each NIC has its own fixed, unique MAC address. A home Wi-Fi router combines a router (forwards packets to destination), a switch (wired ports), and a wireless access point (Wi-Fi).
- **Correct answer:** A **NIC (Network Interface Card)** is the hardware interface (Ethernet/Wi-Fi) connecting a device to a link, identified by a unique burned-in **MAC address**. A home "Wi-Fi router" is a combo of **Router + Switch + Wireless Access Point (WAP)**.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Key takeaway: NIC = device's network door (MAC address); home router = 3-in-1 box (Router + Switch + WAP).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q5 — OSI & TCP/IP Models — Beginner
- **Date:** 2026-12-09
- **Why logged:** partial, flagged by me
- **Question:** Why do we split networking into layers instead of having one single protocol that handles everything from HTML down to Wi-Fi radio signals?
- **My answer:** Each layer has its own separate responsibility, if anything goes wrong we know which layer has the problem, and there is a possibility of a single point of failure.
- **Correct answer:** Layering gives **separation of concerns** (easier to build and debug by layer) and **modularity / interchangeability** — you can swap one layer (e.g., Wi-Fi ↔ Ethernet at Layer 1/2, or HTTP/1.1 ↔ HTTP/3 at Layer 7) without rewriting all the other layers. *(Single point of failure is a topology/hardware concept, not a layering issue.)*
- **Why I got it wrong / key insight:** Nailed separation of concerns & debugging, but confused modularity/swappability with "single point of failure" from topologies.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q6 — OSI & TCP/IP Models — Beginner
- **Date:** 2026-12-09
- **Why logged:** partial
- **Question:** Match Hub, Switch, and Router to their primary OSI layer (1, 2, or 3) and data unit (Bits, Frame, or Packet).
- **My answer:** Hub: Physical, bits; Switch: Data Link, packets; Router: Network, frame.
- **Correct answer:** Hub: Layer 1 (Physical), **Bits**; Switch: Layer 2 (Data Link), **Frames**; Router: Layer 3 (Network), **Packets**.
- **Why I got it wrong / key insight:** Got all 3 layers right, but swapped Frame and Packet. Memory trick: I**P** **P**acket = Layer 3 (Router); Data Link **F**rame = Layer 2 (Switch).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q7 — OSI & TCP/IP Models — Beginner
- **Date:** 2026-12-09
- **Why logged:** flagged by me
- **Question:** From innermost (closest to HTTP data) to outermost (closest to the wire), in what order are the IP header, MAC/Ethernet header, and TCP header added during encapsulation?
- **My answer:** *(After 1 hint)* Transport layer adds TCP header (making a Segment), Network layer adds IP header (Packet), Data Link layer adds MAC/Ethernet header (Frame).
- **Correct answer:** Innermost → Outermost: **TCP header** (Layer 4, Segment) → **IP header** (Layer 3, Packet) → **MAC/Ethernet header** (Layer 2, Frame): `[MAC | IP | TCP | HTTP Data]`.
- **Why I got it wrong / key insight:** Needed 1 hint to trace the full stack top-to-bottom (L4 → L3 → L2). Remember: each layer wraps the previous layer's output like nested envelopes.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q8 — OSI & TCP/IP Models — Beginner
- **Date:** 2026-12-09
- **Why logged:** partial
- **Question:** Which 4 layers make up the TCP/IP model, and which OSI layers get merged into TCP/IP's Application layer?
- **My answer:** Application, Transport, Network, Network Access, and Physical (5 layers); Application merges Application, Presentation, and Session.
- **Correct answer:** The 4-layer TCP/IP model is: **Application**, **Transport**, **Internet** (Network), and **Network Access** (which merges OSI's Data Link + Physical). Application merges OSI's Application, Presentation, and Session. *(Note: some textbooks teach a "5-layer hybrid" model that keeps Physical separate, which is where the 5th layer comes from.)*
- **Why I got it wrong / key insight:** Got the Application merge right, but listed Physical separately from Network Access (4-layer TCP/IP combines Data Link + Physical into Network Access).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q9 — OSI & TCP/IP Models — Beginner
- **Date:** 2026-12-09
- **Why logged:** partial, flagged by me
- **Question:** When a frame passes through a Switch and then a Router: (1) Which header does the Switch read? (2) Which header does the Router read? (3) Does either read the HTTP data?
- **My answer:** Switch reads TCP header; Router reads IP header; neither reads data because it is encrypted in the Application layer by TLS.
- **Correct answer:** (1) Switch (Layer 2) reads the **MAC header** (not TCP!). (2) Router (Layer 3) reads the **IP header**. (3) Neither reads HTTP data because **layering** means a device only inspects headers up to its own layer (L2 for Switch, L3 for Router)—even on unencrypted HTTP! *(TLS encryption is an extra reason nobody in the middle can read HTTPS payloads.)*
- **Why I got it wrong / key insight:** Confused Switch's header (MAC, L2) with TCP (L4). Also: switches/routers ignore L7 data by design (separation of layers), not only because of TLS.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q10 — OSI & TCP/IP Models — Beginner
- **Date:** 2026-12-09
- **Why logged:** partial, flagged by me
- **Question:** If an office upgrades from Wi-Fi to wired Ethernet cables, which OSI layers change, and do web browsers or HTTP servers need any code changes?
- **My answer:** Upgrading from Wi-Fi to wired Ethernet changes the Physical layer while the rest stays the same, because layers are separated by responsibility and flexibility keeps upper layers from becoming obsolete.
- **Correct answer:** **Both Layer 1 (Physical)** (radio waves → electrical signals) and **Layer 2 (Data Link)** (Wi-Fi 802.11 frames → Ethernet 802.3 frames) change. Layers 3–7 (IP, TCP, HTTP, browsers) need zero changes because of layering/modularity.
- **Why I got it wrong / key insight:** Nailed the *why* (modularity), just missed that Wi-Fi vs. Ethernet also changes Layer 2 (Data Link frame format), not only Layer 1.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q11 — Data Link Basics — Beginner
- **Date:** 2026-12-10
- **Why logged:** flagged by me
- **Question:** Your laptop wants to send a packet to Google's IP. Does its ARP Request ask "Who has Google's IP?" or "Who has my home router's IP?" — and why?
- **My answer:** It asks "Who has my home router's IP?" because Google's IP is outside its local subnet, so it only needs the next hop (the router), which then forwards it to the next router and so on.
- **Correct answer:** It asks for **the home router's MAC address** (via the router's IP). Since Google is outside the local LAN, ARP cannot cross routers—your laptop puts Google's IP in the IP header, but the **router's MAC** in the Ethernet frame header for the first hop.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Key takeaway: IP is end-to-end (Laptop → Google), while MAC is hop-by-hop (Laptop → Router).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q12 — Data Link Basics — Beginner
- **Date:** 2026-12-10
- **Why logged:** wrong, flagged by me
- **Question:** Why is an ARP Request sent as a broadcast, while an ARP Reply is sent as a unicast? And why keep an ARP cache?
- **My answer:** *(Didn't know)*
- **Correct answer:** **Request = Broadcast** (`FF:FF:FF:FF:FF:FF`) because the sender doesn't know the target's MAC yet and must ask everyone on the LAN. **Reply = Unicast** because the request already included the sender's MAC, so the target replies directly to just that device. **ARP Cache** saves `IP → MAC` for a few minutes so the LAN isn't flooded with broadcasts before every packet.
- **Why I got it wrong / key insight:** Broadcast when you don't know the MAC yet; Unicast when replying because the requester's MAC was in the request.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q13 — Data Link Basics — Beginner
- **Date:** 2026-12-10
- **Why logged:** flagged by me
- **Question:** In an Ethernet frame, what happens if electrical noise flips a bit before it reaches the receiver's NIC? What catches it, and what does the NIC do?
- **My answer:** The FCS checksum at the receiver's NIC runs CRC (Cyclic Redundancy Check); if it doesn't match the source FCS, at least one bit flipped, and the NIC drops the frame.
- **Correct answer:** The receiver's NIC computes a **CRC** and compares it to the **FCS (Frame Check Sequence)** at the end of the Ethernet frame. If they don't match, the NIC silently **drops the corrupted frame** (upper layers like TCP handle retransmission).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Key takeaway: L2 detects errors via FCS/CRC and drops bad frames; it does *not* retransmit them (TCP at L4 does).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q14 — Data Link Basics — Beginner
- **Date:** 2026-12-10
- **Why logged:** flagged by me
- **Question:** Why couldn't the entire Internet route packets using globally unique MAC addresses instead of inventing IP addresses?
- **My answer:** MAC addresses identify the end node, not the shortest route; routers connect networks and store IP addresses to forward packets to the right LAN.
- **Correct answer:** **MAC addresses are flat** (tied to the manufacturer, not location), so routing by MAC would force every router on Earth to store **billions** of individual device addresses. **IP addresses are hierarchical** (network prefix + host), so routers only store network routes, not every device.
- **Why I got it wrong / key insight:** Good intuition, and the crisp keyword is **flat (MAC) vs. hierarchical (IP)**.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q15 — Data Link Basics — Beginner
- **Date:** 2026-12-10
- **Why logged:** wrong
- **Question:** As a packet travels through 5 routers to YouTube's server, which address stays the same end-to-end, and which address gets rewritten at every hop?
- **My answer:** Destination IP stays the same while Source IP is changed at every hop.
- **Correct answer:** **IP addresses** (both Source and Destination, ignoring NAT) stay the **same end-to-end** so YouTube knows who to reply to. **MAC addresses** (Layer 2 Ethernet frame) get **rewritten at every router hop**.
- **Why I got it wrong / key insight:** Confused Source IP with MAC address. Routers *never* rewrite Source/Dest IP during normal routing—they only swap the Layer 2 MAC header for the next hop.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q16 — DNS & How the Web Works — Beginner
- **Date:** 2026-12-10
- **Why logged:** partial
- **Question:** When opening `http://example.com` on public Wi-Fi, which transport protocol & port does your laptop use to look up `example.com`'s IP?
- **My answer:** HTTP protocol with port 80.
- **Correct answer:** **DNS over UDP port 53** looks up `example.com`'s IP first. *After* getting the IP, the browser connects to the web server over **TCP port 80** for HTTP.
- **Why I got it wrong / key insight:** Mixed up the **DNS lookup** step (UDP :53) with the **HTTP webpage** step (TCP :80) that comes afterward.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q17 — Subnetting & CIDR — Intermediate
- **Date:** 2026-12-10
- **Why logged:** flagged by me
- **Question:** For `192.168.10.0/26`, find host bits (`h`), usable hosts, Network Address, First/Last Usable IPs, and Broadcast Address.
- **My answer:** `h=6`, usable = `64-2 = 62`, Network = `192.168.10.0`, First = `192.168.10.1`, Last = `192.168.10.62`, Broadcast = `192.168.10.63`.
- **Correct answer:** `h = 32 - 26 = 6`; usable = `2^6 - 2 = 62`; Network = `192.168.10.0`; Usable = `.1`–`.62`; Broadcast = `192.168.10.63`.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Key formula: `h = 32 - N`, block size = `2^h`, usable = `2^h - 2`.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q18 — Subnetting & CIDR — Intermediate
- **Date:** 2026-12-10
- **Why logged:** flagged by me
- **Question:** A startup office needs a single subnet for 25 laptops. What is the smallest (tightest-fit) CIDR prefix (`/N`) and how many usable IPs does it provide?
- **My answer:** `h=5`, `32-5=27` (`/27`), usable = `2^5 - 2 = 30`.
- **Correct answer:** **`/27`** (`255.255.255.224`), which gives `2^5 - 2 = 30` usable host IPs (`h=4` only gives 14).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Always pick the smallest `h` where `2^h - 2 >= required_hosts`.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q19 — Subnetting & CIDR — Intermediate
- **Date:** 2026-12-10
- **Why logged:** flagged by me
- **Question:** Your laptop is `192.168.1.70/26`. Are `.70` and `.100` in the same subnet? Will your laptop ARP directly for `.100` or send to the default gateway?
- **My answer:** Yes, block size of `/26` is `2^6 = 64` (`.64–.127`), so both are in the same subnet and the laptop ARPs directly for `192.168.1.100`.
- **Correct answer:** Yes — `/26` has block size `64` (`.0–.63`, `.64–.127`, ...). Both `.70` and `.100` fall in `192.168.1.64/26`, so the laptop ARPs directly for `.100` on the same LAN.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Check subnet boundaries using block size `2^h` (or `IP & Mask`).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q20 — TCP Mechanics — Intermediate
- **Date:** 2026-12-10
- **Why logged:** partial
- **Question:** After a 3-way handshake (`Client seq=1000`, `Server seq=5000`), what `ack` does Server send in `SYN-ACK`, and what `ack` does it send after receiving 1,200 bytes at `seq=1001`?
- **My answer:** `1001` for `SYN-ACK`; initially `1002` for the 1,200 bytes, then `2201` after 1 hint.
- **Correct answer:** `1001` for `SYN-ACK` (`SYN` consumes 1 seq), and **`2201`** (`1001 + 1200`) after receiving 1,200 bytes.
- **Why I got it wrong / key insight:** TCP sequence/ack numbers count **bytes**, not packets (`+1` is only for `SYN`/`FIN` flags).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q21 — TCP Flow & Congestion Control — Intermediate
- **Date:** 2026-12-10
- **Why logged:** flagged by me
- **Question:** A server has `cwnd = 100 KB` and a client advertises `rwnd = 4 KB`. How much unacknowledged data can the server have in flight, and which mechanism is holding it back?
- **My answer:** Server can only send 4 KB unless the client advertises a larger `rwnd`; Flow Control is the bottleneck because the client's receive buffer is nearly full.
- **Correct answer:** **`min(rwnd, cwnd) = 4 KB`** in flight. **Flow Control** is holding the server back to protect the receiver's memory buffer from overflowing.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Key rule: `in_flight <= min(rwnd, cwnd)`. Flow control protects the receiver (`rwnd`); congestion control protects the network (`cwnd`).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q22 — TCP Flow & Congestion Control — Intermediate
- **Date:** 2026-12-11
- **Why logged:** wrong, flagged by me
- **Question:** If `cwnd = 16` segments and a packet drops, what does `cwnd` drop to on (1) 3 Duplicate ACKs vs. (2) a Timeout?
- **My answer:** *(Didn't know)*
- **Correct answer:** (1) **3 Duplicate ACKs:** `cwnd` cuts in **half** (`16 → 8`) — mild loss, later packets are still arriving. (2) **Timeout:** `cwnd` drops to **`1`** (`16 → 1`) and restarts Slow Start (with `ssthresh = 8`) — severe loss, nothing came back.
- **Why I got it wrong / key insight:** 3 Dup ACKs = half (`cwnd / 2`); Timeout = reset to `1`.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q23 — HTTP Evolution — Intermediate
- **Date:** 2026-12-11
- **Why logged:** flagged by me
- **Question:** Why did HTTP/1.1 browsers open 6 separate TCP connections per domain, and why was that wasteful compared to HTTP/2?
- **My answer:** HTTP/1.1 returns responses in fixed order (HTTP HoL blocking), so browsers open 6 parallel TCP connections for speed, wasting resources and increasing congestion; HTTP/2 multiplexes multiple streams over 1 TCP connection.
- **Correct answer:** HTTP/1.1 suffers from **HTTP Head-of-Line blocking** (1 request/response at a time per connection), forcing browsers to open 6 parallel TCP connections (6× handshakes, 6× Slow Starts, 6× server memory). **HTTP/2** multiplexes all streams concurrently over **1** TCP connection.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Key terms: HTTP HoL blocking (1.1) → Multiplexing (2) → Independent QUIC streams (3).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q24 — DHCP & NAT in Detail — Intermediate
- **Date:** 2026-12-11
- **Why logged:** partial, flagged by me
- **Question:** Why does NAT block an unsolicited incoming connection to a home game server (`192.168.1.20:25565`) by default, what router setting fixes it, and why wouldn't IPv6 need NAT?
- **My answer:** The server is on a local IP and the router may have stored a different public port in PAT; IPv6 supports `2^128` devices so every device gets a public IP and needs no NAT.
- **Correct answer:** NAT blocks unsolicited incoming traffic because **no PAT entry exists yet** (nothing inside initiated an outgoing connection), so the router doesn't know which local device to forward it to. **Port Forwarding** fixes this via a static rule (`Public :25565 → 192.168.1.20:25565`). IPv6 (`2^128` addresses) eliminates NAT by giving every device a global public IP.
- **Why I got it wrong / key insight:** Nailed IPv6, but missed that PAT has *no* entry at all for unsolicited incoming connections, and missed the term **Port Forwarding**.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q25 — Network Security Basics — Intermediate
- **Date:** 2026-12-11
- **Why logged:** partial
- **Question:** Why doesn't HTTPS (TLS) just use Asymmetric encryption for the entire webpage download instead of switching to a Symmetric session key after the handshake?
- **My answer:** After the handshake both sides trust each other, so no need to check every time—just encrypt and send.
- **Correct answer:** **Performance / CPU speed:** asymmetric math (RSA/ECDHE) is **100×–1,000× slower** than symmetric encryption (AES). TLS uses asymmetric crypto *only* during the handshake to safely agree on a shared **Symmetric Session Key**, then switches to fast AES for bulk data.
- **Why I got it wrong / key insight:** The key reason for switching from asymmetric to symmetric is **speed/CPU efficiency**, not just skipping repeated trust checks.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q26 — Socket I/O Models — Advanced
- **Date:** 2026-12-12
- **Why logged:** flagged by me
- **Question:** With 50,000 connected chat users where only 5 send a message per ms, why does `epoll` beat 1-thread-per-client (Blocking) and `select`/`poll`?
- **My answer:** Blocking needs 50k threads (huge CPU/RAM overhead); `select` has a max cap and scans `O(N)`; `poll` removes the cap but still scans `O(N)`; `epoll` returns only the active sockets in `O(1)` per event without rescanning or busy-polling.
- **Correct answer:** Blocking wastes GBs of RAM + context switches for 50k threads. `select` (1,024 cap) and `poll` both scan all `O(N)` = 50,000 sockets every wakeup. `epoll` tracks ready sockets in the kernel and returns only the 5 active ones (`O(ready)` / `O(1)` per event) with 1 thread.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* `epoll` scales to 100k+ idle connections because work scales with **active** events, not total connections.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q27 — Socket I/O Models — Advanced
- **Date:** 2026-12-12
- **Why logged:** wrong
- **Question:** In a single-threaded `epoll` event loop (Node.js / `asyncio`) serving 10,000 users, what happens to the other 9,999 users if one request runs a heavy CPU task in the event-loop thread, and how do real systems avoid this?
- **My answer:** *(Didn't know)*
- **Correct answer:** All **9,999 other users freeze/stall** because the single thread is stuck doing CPU work instead of looping back to `epoll` to serve sockets. Real systems keep the event loop strictly for fast I/O and offload CPU-heavy tasks to a **worker thread/process pool** (plus run 1 event-loop process per CPU core, like Nginx).
- **Why I got it wrong / key insight:** Event loops scale **I/O-bound** concurrency, not **CPU-bound** work—never block the event loop thread!
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q28 — Wire-Level Debugging — Advanced
- **Date:** 2026-12-12
- **Why logged:** partial, flagged by me
- **Question:** Over a VPN, `ping` and `ssh` prompt work, but large API responses hang forever. Explain why (MTU, `DF`, ICMP) and list the fixes.
- **My answer:** Explained MTU/VPN overhead, `DF=1`, and ICMP Fragmentation Needed accurately; didn't know the fixes.
- **Correct answer:** VPN headers shrink effective MTU (< 1,500B). With `DF=1`, large packets get dropped; if a firewall blocks the **ICMP Fragmentation Needed** reply, it creates a **PMTUD Black Hole**. **3 fixes:** (1) Allow ICMP Type 3 Code 4 in firewalls; (2) Lower the VPN interface MTU (e.g., `1400`); (3) Enable **TCP MSS Clamping** on the VPN router so `SYN` negotiates a smaller MSS (e.g., `1360`).
- **Why I got it wrong / key insight:** Nailed the root cause; remember the 3 fixes: **Allow ICMP**, **Lower MTU**, or **MSS Clamping**.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q29 — BGP & Internet-Scale Routing — Advanced
- **Date:** 2026-12-12
- **Why logged:** flagged by me
- **Question:** Why doesn't the public Internet just run OSPF across all 70,000 ISPs instead of BGP?
- **My answer:** OSPF would force routers to remember every network and link across all ASes (unscalable), and OSPF is an interior protocol for one trusted org with no concept of business policy for which traffic to pass.
- **Correct answer:** (1) **Scale:** Sharing every link across 70,000+ ASes and running Dijkstra globally would melt routers. (2) **Policy & Trust:** Competing ISPs won't expose internal topologies and need **business-policy routing** (Customer > Peering > Transit), not blind fastest-link routing.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* OSPF = scale of 1 org, speed-based; BGP = Internet-scale, policy-based.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q30 — Load Balancing, Proxies & CDNs — Advanced
- **Date:** 2026-12-12
- **Why logged:** partial
- **Question:** Should you use an L4 or L7 load balancer to route `/api/payments` to Payments servers and `/static/*` to Storage servers, and why?
- **My answer:** L7 for `/api/payments`, L4 for `/static/*`.
- **Correct answer:** You **must use L7** for this load balancer! An **L4** load balancer only sees IP + Port (`:443`) and **cannot read the URL path** (`/api/payments` vs `/static/*`), which is encrypted inside HTTPS. *(If you wanted L4/CDN speed for static files, you'd put them on a separate domain like `cdn.myapp.com`.)*
- **Why I got it wrong / key insight:** Any routing decision based on **URL path, HTTP headers, or cookies** requires **L7** (and TLS termination).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q31 — DNS Internals & Security — Advanced
- **Date:** 2026-12-12
- **Why logged:** flagged by me
- **Question:** Before migrating `myapp.com` to a new IP when `TTL = 86400` (24h), what happens if you swap the IP directly, and what should you do 24 hours before?
- **My answer:** Resolvers keep caching the old IP for up to 24 hours so users hit the dead old server and get errors; you should lower TTL to `60s` 24 hours before the migration.
- **Correct answer:** Without lowering TTL first, cached resolvers keep sending users to the old IP for up to 24 hours. Lowering `TTL` to `60s` at least 24 hours ahead lets old caches expire cleanly so users switch to the new IP within 1 minute.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Always lower DNS TTL **before** (not during) an IP migration.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q32 — DNS Internals & Security — Advanced
- **Date:** 2026-12-12
- **Why logged:** flagged by me
- **Question:** What is the difference between DoH/DoT and DNSSEC? Which hides your DNS queries from your ISP/Wi-Fi, and which prevents forged DNS records?
- **My answer:** DoH/DoT encrypts the query between user and recursive resolver (hides domains from ISP/Wi-Fi); DNSSEC digitally signs records so resolvers verify the IP came from the domain owner (prevents forged IPs).
- **Correct answer:** **DoH (`:443`) / DoT (`:853`)** = **Privacy/Encryption** between client and recursive resolver (DoH blends into HTTPS `:443`). **DNSSEC** = **Authenticity/Integrity** via cryptographic signatures on DNS records (no encryption).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* DoH/DoT = encrypted tunnel; DNSSEC = signed records. You need both for full privacy + integrity.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q33 — Wireless & Modern Real-Time Protocols — Advanced
- **Date:** 2026-12-12
- **Why logged:** flagged by me
- **Question:** Pick REST, SSE, or WebSockets for (1) AI token streaming from server to browser, and (2) a live multiplayer whiteboard/chat app.
- **My answer:** (1) SSE (1-way HTTP stream so tokens appear immediately without waiting for the whole response); (2) WebSockets (persistent full-duplex connection so both sides push tiny updates without reconnecting).
- **Correct answer:** (1) **SSE** (Server-Sent Events) for 1-way server→client streaming over standard HTTP; (2) **WebSockets** (`wss://`) for persistent, full-duplex two-way messaging.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Use SSE when only the server pushes; use WebSockets when both client and server push frequently.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q34 — Wireless & Modern Real-Time Protocols — Advanced
- **Date:** 2026-12-12
- **Why logged:** flagged by me
- **Question:** Why do internal microservices often prefer gRPC over REST + JSON over HTTP/1.1?
- **My answer:** Microservices send lots of data; gRPC uses Protobuf (compact binary instead of text JSON, faster to parse) and runs on HTTP/2 (multiplexing multiple streams over one connection).
- **Correct answer:** (1) **Protobuf:** Compact binary format (smaller payload + much faster serialization than text JSON) with strict schemas. (2) **HTTP/2:** Multiplexes many concurrent RPCs over 1 TCP connection with header compression and bi-directional streaming.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* gRPC = HTTP/2 + Protobuf (fast internal RPCs).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*
