# Computer Networks — Notes

*(Concise, exam/interview-ready notes added after each topic.)*


---

## 1. What is a Computer Network? (Beginner)

- **Computer network:** **Nodes** (laptops, phones, servers, routers) connected by **links** (cables, fiber, Wi-Fi radio waves) to share data and resources.
- **LAN (Local Area Network):** Small geographic area you control (home, office floor); fast, low delay. Covers *both* sending and receiving locally.
- **WAN (Wide Area Network):** Spans cities/countries by connecting multiple LANs (e.g., home → ISP → YouTube data center).
- **Circuit Switching:** Reserves a dedicated end-to-end path upfront (like old landlines). Wastes capacity during silence; a broken link drops the whole connection.
- **Packet Switching:** Splits data into small labeled **packets** that share links dynamically and reassemble at the destination.
- **Why the Internet uses Packet Switching:** Web/app traffic is *bursty* (idle most of the time). Sharing links keeps utilization high and lets packets route around broken links.
- **Trade-off of Packet Switching:** Packets may queue at busy routers (delay/jitter) or get dropped under heavy congestion.

```
Circuit Switching:  [Alice reserves entire wire ================>] (Bob waits)
Packet Switching:   [A1] [B1] [A2] [B2] [A3] ---> shared wire ---> reassembled
```

- **Common mistakes:** Thinking LAN vs. WAN depends on traffic direction (upload vs. download) instead of physical scope/geography.
- **Code demo:** [01_packet_vs_circuit.py](file:///d:/Notes/CoreCS/ComputerNetworks/code/01_packet_vs_circuit.py)
- **Interview/exam one-liner:** *"The Internet uses packet switching because bursty traffic sharing dynamic links is far more efficient and fault-tolerant than reserving idle dedicated circuits."*

---

## 2. Network Devices & Topologies (Beginner)

- **NIC (Network Interface Card):** Hardware interface (Ethernet port or Wi-Fi chip) that connects a device to a link; has a unique, burned-in **MAC address**.
- **Hub (obsolete):** Dumb repeater inside a LAN; broadcasts every incoming packet to *all* ports → collisions, wasted bandwidth, no privacy.
- **Switch:** Smart LAN device; learns which **MAC address** is on which port and forwards traffic *only* to the destination port.
- **Router:** Connects **different networks** (e.g., home LAN ↔ ISP/WAN) and chooses the best path using **IP addresses**.
- **Home "Wi-Fi Router":** A 3-in-1 combo box containing a **Router** + **Switch** (Ethernet ports) + **Wireless Access Point (WAP)**.
- **Star Topology:** All devices connect to one central switch/router (used in modern LANs). One broken cable = only that device drops; central switch failure = whole LAN down.
- **Mesh Topology:** Multiple redundant links between nodes (used in WANs / Internet backbone). No single point of failure; traffic routes around broken links.

```
Home LAN (Star)          WAN (Partial Mesh)
[PC]--[Switch/Router]----[ISP R1]---[R2]
[Phone]--/                  \       /
                             [R3]--[R4]
```

- **Common mistakes:** Confusing a **switch** (connects devices *inside* one LAN by MAC) with a **router** (connects *separate* networks by IP).
- **Code demo:** [02_hub_vs_switch.py](file:///d:/Notes/CoreCS/ComputerNetworks/code/02_hub_vs_switch.py)
- **Interview/exam one-liner:** *"Switches forward frames within a LAN using MAC addresses, while routers forward packets between different networks using IP addresses."*

---

## 3. OSI & TCP/IP Models (Beginner)

- **Why layering?** Gives **separation of concerns** (easier to build & debug per layer) and **modularity/swappability** (change Wi-Fi to Ethernet without rewriting apps).
- **OSI Model (7 layers, bottom → top):**
  1. **Physical** (Bits — NIC, Hub, cables/Wi-Fi)
  2. **Data Link** (Frames — Switch, MAC address, Ethernet)
  3. **Network** (Packets — Router, IP address)
  4. **Transport** (Segments — TCP/UDP, ports)
  5. **Session** (Start/manage/end sessions)
  6. **Presentation** (Encryption, compression, encoding — e.g. TLS)
  7. **Application** (User-facing protocols — HTTP, DNS)
- **TCP/IP Model (4 layers, real Internet):** **Network Access** (OSI 1–2) → **Internet** (OSI 3) → **Transport** (OSI 4) → **Application** (OSI 5–7).
- **Encapsulation (sending):** Each layer wraps a header around the data from above:
  `Data` → `[TCP | Data]` (Segment) → `[IP | TCP | Data]` (Packet) → `[MAC | IP | TCP | Data]` (Frame) → `Bits`.
- **De-encapsulation (receiving):** Receiver strips headers in reverse order (L2 → L3 → L4 → L7).
- **Why every packet needs headers (and overhead):** Because packets from many apps/users share links and can arrive out of order, each packet needs **MAC** (local hop), **IP** (end host), and **TCP** (app/port + sequence # for reassembly). Overhead is small for normal data: ~58 bytes of headers (18 Ethernet + 20 IPv4 + 20 TCP) in a 1,500-byte MTU ≈ **3.8%**.

- **Common mistakes:** Swapping **Frame** (L2, Switch) and **Packet** (L3, Router), or counting Physical as a separate 5th layer in the 4-layer TCP/IP model.
- **Code demo:** [03_encapsulation.py](file:///d:/Notes/CoreCS/ComputerNetworks/code/03_encapsulation.py)
- **Interview/exam one-liner:** *"OSI is a 7-layer reference model, while TCP/IP is the 4-layer model the Internet uses; data is encapsulated top-down from Segment to Packet to Frame to Bits."*

---

## 4. Data Link Basics (Beginner)

- **MAC Address:** 48-bit (6-byte) hardware ID burned into every NIC (`3C:22:FB:A1:09:4E`). First 3 bytes = manufacturer, last 3 = device serial. Works **only inside one LAN (hop-by-hop)**.
- **Ethernet Frame:** `[Dest MAC (6B) | Src MAC (6B) | Type (2B) | IP Packet | FCS (4B)]`.
- **FCS (Frame Check Sequence) / CRC:** Receiver's NIC runs CRC; if it doesn't match FCS, a bit flipped → NIC **silently drops** the frame (L2 detects errors; L4 TCP retransmits).
- **ARP (Address Resolution Protocol):** Resolves `IP → MAC` inside a LAN.
  - **ARP Request:** **Broadcast** (`FF:FF:FF:FF:FF:FF`) — *"Who has IP X? Tell my MAC."*
  - **ARP Reply:** **Unicast** — target replies directly to requester's MAC.
  - **ARP Cache:** Saves `IP → MAC` for a few minutes to avoid constant broadcasts.
- **End-to-End vs. Hop-by-Hop:** **IP** stays the same end-to-end (Laptop → Google), while **MAC** is rewritten at every router hop (Laptop → Router 1 → Router 2 → Server).
- **Switch vs. Router Tables:** Switch reads **Dest MAC** (never IP). Router uses **Routing Table (L3)** to pick next-hop IP, then **ARP Table (L2)** to get next-hop MAC.

- **Common mistakes:** Thinking ARP asks for a remote server's MAC (it asks for your **gateway/router's MAC**), or confusing a router's **Routing Table** with its **ARP Table**.
- **Interview/exam one-liner:** *"IP addresses route packets end-to-end across networks, while ARP resolves the next hop's IP to a MAC address for hop-by-hop Ethernet frame delivery."*

---

## 5. IP Addressing Basics (Beginner)

- **IPv4 Structure:** **32 bits** (4 octets of 8 bits each), written as `A.B.C.D` where each octet is `0–255` (~4.3 billion total addresses).
- **Two parts:** **Network ID** (which LAN) + **Host ID** (which device in that LAN). Hierarchical so routers only store network prefixes, not every device on Earth.
- **Public IPs:** Globally unique and routable on the Internet (e.g., `8.8.8.8`).
- **Private IPs (RFC 1918):** Reused freely inside LANs; **never routed** on the public Internet:
  - `10.0.0.0 – 10.255.255.255`
  - `172.16.0.0 – 172.31.255.255`
  - `192.168.0.0 – 192.168.255.255`
- **Loopback (`127.0.0.1` / `localhost`):** Always points to **this exact machine**; OS loops traffic internally without touching Wi-Fi/Ethernet NICs.
- **NAT (Network Address Translation):** Router swaps your LAN's private source IP for its **one Public IP** (and tracks the mapping in a **NAT table** so replies return to the right device).

```
Laptop (192.168.1.5) ---> [Home Router / NAT] ---> Internet (8.8.8.8)
                           swaps 192.168.1.5
                           <-> 203.0.113.10 (Public IP)
```

- **Common mistakes:** Thinking `192.168.x.x` can be reached directly over the public Internet without NAT.
- **Interview/exam one-liner:** *"Private IPs let every LAN reuse the same address space locally, while NAT translates them into a router's public IP so billions of devices can share ~4.3 billion IPv4 addresses."*

---

## 6. Ports, Sockets & Transport Overview (Beginner)

- **Port (16-bit, `0–65535`):** Identifies a specific app/connection on a machine (like an apartment number inside an IP "building").
  - **Well-known (`0–1023`):** `22` = SSH, `53` = DNS, `80` = HTTP, `443` = HTTPS.
  - **Ephemeral ports (high temporary ports):** OS auto-assigns a unique one per outgoing tab/client connection so replies reach the right tab.
- **Socket:** An **`IP:Port` pair** (e.g. `192.168.1.5:55534`), acting as one communication endpoint.
- **Client–Server:** Server listens passively on a well-known port; client initiates from an ephemeral port.
- **TCP (Reliable, Ordered):** Connection-oriented (handshake first), retransmits lost packets, preserves order. Used for Web (HTTP/S), downloads, email, SSH.
- **UDP (Fast, Low-Latency):** Connectionless ("fire and forget"), no delivery/order guarantee, tiny 8B header. Used for live video/voice, gaming, DNS.

```
Tab 1: 192.168.1.5:55534 \
                          ---> Internet ---> Server 93.184.216.34:443
Tab 2: 192.168.1.5:55535 /
```

- **Common mistakes:** Thinking a port is physical hardware (it's a software number in the TCP/UDP header), or thinking UDP is for when lag *doesn't* matter (it's for when **low latency** matters most and old lost packets shouldn't stall new ones).
- **Code demo:** [06_tcp_vs_udp_sockets.py](file:///d:/Notes/CoreCS/ComputerNetworks/code/06_tcp_vs_udp_sockets.py)
- **Interview/exam one-liner:** *"An IP identifies the host, a port identifies the process, a socket is `(IP, Port)`, and TCP trades latency for reliability while UDP trades reliability for speed."*

---

## 7. DNS & How the Web Works (Beginner)

- **URL Anatomy (`https://api.shop.com:8443/v1/orders?status=open`):**
  - `https` = **Protocol** | `api.shop.com` = **Domain/Hostname** | `8443` = **Port** (defaults: `80` HTTP, `443` HTTPS) | `/v1/orders` = **Path** | `status=open` = **Query string**.
- **DNS (Domain Name System):** The Internet's phonebook—translates human domain names (`google.com`) to **IP addresses** (`142.250.190.46`).
- **Why UDP :53?** DNS queries are tiny (1 request, 1 reply); UDP avoids TCP's 3-way handshake latency.
- **DNS Caching:** Checks Browser → OS → Router/ISP Resolver cache first; only on a cache miss does the resolver query Root → TLD (`.com`) → Authoritative DNS servers.
- **Full Web Request Flow:**
  1. **DNS Lookup** (UDP `:53`) → get server IP
  2. **TCP Handshake** (`:443`) → reliable connection
  3. **TLS Handshake** → verify server & agree on encryption keys
  4. **HTTP Request / Response** → `GET /` → `200 OK` + HTML
- **HTTP vs. HTTPS:** HTTP is plaintext; **HTTPS** wraps HTTP in **TLS encryption** so snoops on public Wi-Fi or ISPs cannot read or tamper with your data.

- **Common mistakes:** Confusing a DNS failure (`ERR_NAME_NOT_RESOLVED`) with a dead Internet connection—typing the raw IP skips DNS completely.
- **Interview/exam one-liner:** *"Visiting a URL runs DNS (UDP 53) to resolve the IP, TCP to open a reliable connection, TLS (for HTTPS) to encrypt it, and HTTP to exchange the page."*

---

## 8. Subnetting & CIDR (Intermediate)

- **CIDR (`/N`):** First `N` bits (from left) = **Network ID**; remaining `h = 32 - N` bits = **Host ID**.
- **Subnet Mask:** `N` binary `1`s followed by `h` binary `0`s (e.g., `/24` = `255.255.255.0`, `/26` = `255.255.255.192`).
- **Block Size & Usable Hosts:**
  - Total IPs in subnet = `2^h` (also the **block size** for `/24`–`/32`).
  - **Usable hosts** = **`2^h - 2`** (reserves first IP = **Network Address**, last IP = **Broadcast Address**).
- **Common Masks Cheat Sheet:** `/24` → 254 hosts | `/25` → 126 | `/26` → 62 | `/27` → 30 | `/28` → 14 | `/30` → 2 (router links).
- **Same Subnet Check:** Compute `(IP AND Subnet Mask)` for source and destination. Match → same LAN (ARP directly); mismatch → send to default gateway (router).
- **Why subnet masks exist:** Without a mask, an IP like `192.168.1.70` is ambiguous (you can't tell where Network ends and Host begins). The mask sets that divider line so devices can decide *"same LAN vs. router"* and admins can split huge IP blocks into smaller, isolated LANs without broadcast noise or wasted IPs.

```
Example: 192.168.1.0/26  (h = 6, block size = 64)
  Subnet 1: .0   (.1–.62 usable,   .63 broadcast)
  Subnet 2: .64  (.65–.126 usable, .127 broadcast)
```

- **Common mistakes:** Forgetting to subtract `2` (Network + Broadcast), or assuming two IPs like `.70` and `.100` are in different subnets without checking the block size.
- **Interview/exam one-liner:** *"In CIDR `/N`, `h = 32 - N` host bits give a block size of `2^h` and `2^h - 2` usable hosts; `(IP AND Mask)` decides whether traffic stays local or goes to the router."*

---

## 9. Routing & Forwarding (Intermediate)

- **Forwarding (Data Plane):** Per-packet, fast — looks up Destination IP in the routing table and sends the packet out the matching port.
- **Routing (Control Plane):** Network-wide, background — computes best paths and builds/updates the routing table.
- **Longest Prefix Match:** When multiple routes match a Destination IP, the router always picks the **most specific** prefix (largest `/N`, e.g., `/24` beats `/16` beats default `0.0.0.0/0`).
- **Default Route (`0.0.0.0/0`):** Catch-all route used when no more-specific prefix matches (e.g., home router → ISP).
- **Static vs. Dynamic Routing:**
  - **Static:** Manually entered; simple, no protocol overhead, doesn't adapt to broken links.
  - **OSPF** *(IGP — inside one org/AS)*: Dynamic; picks shortest/fastest path using link speed.
  - **BGP** *(EGP — between ISPs/orgs)*: Dynamic; connects the global Internet across Autonomous Systems.
- **TTL (Time To Live):** Hop counter decremented by 1 at each router; at `0`, packet is dropped and router sends **ICMP Time Exceeded** (prevents infinite routing loops).
- **`ping` & `traceroute`:** `ping` uses **ICMP Echo Request/Reply**; `traceroute` sends `TTL = 1, 2, 3...` so each hop returns ICMP Time Exceeded.
- **How OSPF Finds & Repairs Routes:** Routers never run pathfinding per packet; in the background they share link costs (based on speed), build the same network graph, run **Dijkstra's algorithm** to save the best first hop in the routing table, and on a link failure ("Hello" heartbeat stops) flood a Link Down update so all routers recompute backup paths.

- **Common mistakes:** Confusing **Routing** (building the table) with **Forwarding** (using the table), or thinking routers pick the first matching row instead of the **Longest Prefix Match**.
- **Interview/exam one-liner:** *"Routing builds the map (OSPF/BGP), forwarding moves each packet using Longest Prefix Match, and TTL + ICMP stop routing loops and power `ping`/`traceroute`."*

---

## 10. UDP in Depth (Intermediate)

- **UDP Header (8 bytes total — 4 fields × 2 bytes):**
  `[ Source Port (2B) | Dest Port (2B) | Length (2B) | Checksum (2B) ]`
  *(Compare with TCP's 20-byte minimum header; no Seq/Ack, no window, no connection state.)*
- **Why Checksum without Retransmission?** Dropping corrupted datagrams (bad port or flipped DNS IP) is far better than silently handing garbage data to the app.
- **Length & MTU:** Kept <= ~1,472B in practice so `1472 + 8 (UDP) + 20 (IP)` fits inside a 1,500B Ethernet MTU without IP fragmentation.
- **Message Boundaries (Datagrams):** UDP preserves boundaries (`send("PING")` + `send("PONG")` → two separate reads). TCP is a raw byte stream (can merge/split into `"PINGP"` + `"ONG"`).
- **4 Big Use Cases:**
  1. Tiny request–reply: **DNS**, **DHCP**, **NTP**.
  2. Real-time media/gaming: **VoIP**, **WebRTC**, **online games** (fresh data > stale retransmissions).
  3. **Broadcast / Multicast:** 1-to-many delivery (impossible with 1-to-1 TCP).
  4. **QUIC / HTTP/3:** Builds custom reliability + TLS in user space on top of UDP so browsers/apps can iterate without waiting on OS kernel updates.

- **Common mistakes:** Assuming UDP has no error checking (it has a 16-bit checksum and drops bad packets), or expecting TCP to preserve `send()` boundaries.
- **Interview/exam one-liner:** *"UDP's 8-byte header preserves message boundaries and enables 1-to-many broadcast and low-latency user-space protocols like QUIC/HTTP3."*

---

## 11. TCP Mechanics (Intermediate)

- **3-Way Handshake (Opening):** Proves both sides can send & receive and syncs starting Sequence Numbers:
  `Client --SYN(seq=x)--> Server --SYN-ACK(seq=y, ack=x+1)--> Client --ACK(ack=y+1)--> Server` (`ESTABLISHED`).
- **Why 3 steps, not 2?** Without the 3rd `ACK`, the server wouldn't know the client received its `SYN-ACK` and starting sequence number.
- **Seq & Ack Numbers:** TCP counts **bytes**, not packets.
  - `Seq` = byte offset of first byte in segment.
  - `Ack` = next byte expected (`seq + len(data)`; `+1` only for `SYN`/`FIN`).
- **4-Way Teardown (Closing):** TCP is **full-duplex**, so each direction closes independently (`FIN` → `ACK`, then `FIN` → `ACK` once the other side finishes sending).
- **`TIME_WAIT` (~60s / 2×MSL):** Client waits after final `ACK` so: (1) if final `ACK` is lost, it can re-ACK a resent `FIN`; (2) stray delayed packets on the wire expire before the port is reused.

```
Open:   SYN(100) -> SYN-ACK(300, ack=101) -> ACK(ack=301)
Data:   Send 1200B (seq=101) -> ACK(ack=1301)
Close:  FIN -> ACK ... FIN -> ACK -> [TIME_WAIT] -> CLOSED
```

- **Common mistakes:** Adding `+1` to `ack` for normal data segments (TCP counts **bytes**: `seq + payload_bytes`), or forgetting why `TIME_WAIT` exists.
- **Interview/exam one-liner:** *"TCP uses a 3-way handshake to confirm two-way reachability, byte-level Seq/Ack numbers for ordered reliability, and a 4-way teardown with `TIME_WAIT` for clean full-duplex closing."*

---

## 12. TCP Flow & Congestion Control (Intermediate)

- **Flow Control (`rwnd`):** Protects the **Receiver** (prevents overflowing its buffer). Receiver advertises free buffer space `rwnd` in every `ACK`.
- **Congestion Control (`cwnd`):** Protects the **Network** (prevents flooding routers in the middle).
- **Sliding Window Rule:** Max unacknowledged bytes in flight = **`min(rwnd, cwnd)`**.
- **Slow Start:** Start at `cwnd = 1` (or small initial window) and **double** `cwnd` every RTT (`1 → 2 → 4 → 8...`) until reaching `ssthresh`.
- **AIMD (Congestion Avoidance):** Above `ssthresh`, grow linearly (**+1** segment per RTT).
- **Packet Loss Response:**
  - **3 Duplicate ACKs (Fast Retransmit — mild loss):** Later packets are still arriving, so resend missing packet immediately and cut **`cwnd` in half** (`cwnd / 2`).
  - **Timeout (severe loss):** Zero ACKs came back, so set `ssthresh = cwnd / 2`, drop **`cwnd` to `1`**, and restart Slow Start.

```
cwnd:  1 -> 2 -> 4 -> 8 (ssthresh) -> 9 -> 10 ... [3 Dup ACKs] -> 5 -> 6 ...
                                                   [Timeout]    -> 1 -> 2 -> 4 ...
```

- **Common mistakes:** Mixing up `rwnd` (receiver's limit) with `cwnd` (network's limit), or dropping `cwnd` to `1` on 3 Duplicate ACKs (that's only for Timeouts; 3 Dup ACKs halves `cwnd`).
- **Interview/exam one-liner:** *"TCP caps in-flight data at `min(rwnd, cwnd)`: Slow Start doubles `cwnd` to `ssthresh`, AIMD grows `+1` per RTT, 3 Dup ACKs halve `cwnd`, and Timeouts reset `cwnd` to `1`."*

---

## 13. HTTP Evolution (Intermediate)

- **HTTP Basics:** Stateless request–response protocol (methods: `GET`, `POST`, `PUT`, `DELETE`). Login state is carried via **cookies / auth tokens** in request headers.
- **Status Codes:** `2xx` = Success (`200 OK`) | `3xx` = Redirect (`301`) | `4xx` = Client error (`401`, `404`) | `5xx` = Server error (`500`, `502`).
- **HTTP/1.1 (TCP):** Adds `Keep-Alive` (reuses 1 TCP connection), but suffers from **HTTP Head-of-Line (HoL) blocking** (1 request/response at a time per connection → browsers open **6 parallel TCP connections**).
- **HTTP/2 (TCP):** Adds **Multiplexing** (interleaves many streams over **1** TCP connection) + **HPACK header compression**. Still suffers from **TCP HoL blocking** (1 lost TCP packet stalls *all* streams).
- **HTTP/3 (QUIC over UDP):** Runs **QUIC** (UDP + built-in TLS 1.3) in user space; streams are **independent** (no cross-stream HoL blocking) and setup is **1-RTT / 0-RTT**. Falls back to HTTP/2 if a firewall blocks UDP `:443`.

```
HTTP/1.1:  [Conn 1: Req1 -> Wait -> Resp1] + 5 more TCP connections
HTTP/2:    [1 TCP Conn: Stream1 + Stream2 interleaved] -> 1 lost pkt stalls ALL
HTTP/3:    [1 QUIC/UDP Conn: Stream1 | Stream2 independent] -> 1 lost pkt stalls ONLY that stream
```

- **Common mistakes:** Confusing **HTTP HoL blocking** (1.1: sequential requests) with **TCP HoL blocking** (2: one lost TCP packet stalls all multiplexed streams).
- **Interview/exam one-liner:** *"HTTP/1.1 had HTTP HoL blocking, HTTP/2 fixed it with multiplexing over 1 TCP connection (leaving TCP HoL blocking), and HTTP/3 solved that using independent QUIC streams over UDP."*

---

## 14. DHCP & NAT in Detail (Intermediate)

- **DHCP (UDP `:68` ↔ `:67`):** Automatically leases network config to new devices via **DORA**:
  1. **Discover** (Broadcast) → *"Need an IP!"*
  2. **Offer** → *"Here's `192.168.1.42` for 24h."*
  3. **Request** (Broadcast) → *"I'll take `.42`!"*
  4. **Acknowledge** → Delivers **IP + Subnet Mask + Default Gateway + DNS Server**.
- **PAT (Port Address Translation):** What home NAT actually does — translates **both Private IP and Source Port** into `Public IP : Unique Port` so multiple LAN devices can share 1 Public IP simultaneously without port collisions.
- **Port Forwarding:** NAT drops unsolicited *incoming* traffic (no PAT entry exists yet). Port forwarding adds a static rule (`Public :25565 → 192.168.1.20:25565`) so external users can reach a home server.
- **IPv6 (128-bit):** `2^128` (~340 undecillion) addresses written in hex (`2001:db8::1`), giving every device a globally unique public IP and removing the need for NAT.

- **Common mistakes:** Thinking PAT already has an entry for incoming traffic to a home server (it doesn't—you need **Port Forwarding**), or forgetting that DHCP's Request is broadcast so other DHCP servers withdraw their offers.
- **Interview/exam one-liner:** *"DHCP uses UDP broadcasts (DORA) to assign IP, mask, gateway, and DNS; PAT multiplexes many LAN devices behind one public IP using unique ports; IPv6's 128-bit space removes the need for NAT."*

---

## 15. Network Security Basics (Intermediate)

- **Symmetric vs. Asymmetric Encryption:**
  - **Symmetric (AES):** 1 shared key; **100×–1,000× faster** → used to encrypt all bulk HTTP data *after* the handshake.
  - **Asymmetric (RSA / ECDHE):** Public + Private key pair; **slow** → used *only in the handshake* to prove identity and safely agree on the Symmetric Session Key.
- **TLS Certificates & CAs:** A certificate binds a domain name to its Public Key, digitally signed by a trusted **Certificate Authority (CA)**. Browsers ship with built-in **Root CAs** to catch fake/self-signed certs.
- **TLS 1.3 Handshake (1-RTT):** `ClientHello` (ciphers + key share) ↔ `ServerHello` + Certificate + key share → both derive the same Symmetric Session Key → encrypted HTTP begins.
- **Firewalls:**
  - **Stateless (Packet Filter):** Checks each packet alone (`IP, Port, Protocol`) against Allow/Deny rules.
  - **Stateful:** Tracks active connections; allows incoming replies to *your* outgoing requests while dropping unsolicited incoming traffic.

- **Common mistakes:** Thinking HTTPS uses asymmetric encryption for the whole download (way too slow—it only uses it in the handshake to establish a fast symmetric key).
- **Interview/exam one-liner:** *"TLS uses slow asymmetric crypto and CA-signed certificates in a 1-RTT handshake to prove identity and agree on a fast symmetric AES session key."*

---

## 16. Socket I/O Models (Advanced)

- **C10K Problem:** Handling 10,000+ concurrent sockets efficiently on one machine without spawning 10,000 threads.
- **Blocking I/O:** `recv()` freezes the thread until data arrives → 1 thread per client → huge RAM + OS context-switch overhead.
- **Non-Blocking I/O:** `setblocking(False)` returns immediately (`EWOULDBLOCK`), but looping over 10k sockets wastes **100% CPU** busy-polling idle sockets.
- **I/O Multiplexing (Event Loop):** Thread sleeps in the kernel until at least one socket is ready:
  - **`select`:** `O(N)` scan per wakeup, hard cap (~1,024 FDs), copies FD list every call.
  - **`poll`:** Removes the 1,024 cap, still `O(N)` scan of all sockets per wakeup.
  - **`epoll` (Linux) / `kqueue` (macOS) / IOCP (Windows):** **`O(ready)`** (`O(1)` per active event) — kernel returns *only* ready sockets; scales to **100k+ connections** (Nginx, Redis, Node.js, Go).
- **The Event-Loop Trap:** Never run heavy **CPU-bound** work inside a single-threaded event loop—it freezes *all* other connected clients until finished. Offload CPU work to a thread/process pool.

- **Common mistakes:** Thinking `epoll` makes CPU-bound work faster (it only scales **I/O-bound** concurrency), or thinking `poll` is `O(1)` (only `epoll`/`kqueue` are `O(ready)`).
- **Interview/exam one-liner:** *"Blocking wastes threads, non-blocking busy-polling wastes CPU, `select`/`poll` scan `O(N)` sockets, while `epoll` returns only ready sockets in `O(ready)` to scale 100k+ I/O connections—as long as you never block the loop with CPU work."*

---

## 17. Wire-Level Debugging (Advanced)

- **Reading TCP Traces (`tcpdump` / Wireshark):**
  - `SYN` → nothing (retries): Firewall silently dropping packets, or host/route down.
  - `SYN` → `RST` immediately: Server is **alive**, nothing is listening on that port (service crashed).
  - `3 Dup ACKs` → `Retransmission`: Packet loss / congestion on the path.
  - Fast `SYN`/`SYN-ACK` (e.g., 20 ms) + fast `ACK` for `GET`, then long pause before `200 OK`: **Network is healthy — backend app/DB is slow**.
- **MTU vs. MSS:**
  - **MTU** = max L3 IP packet in one frame (**1,500B** on Ethernet).
  - **MSS** = max TCP payload (`1,500 - 20 IP - 20 TCP = 1,460B`), negotiated in `SYN`/`SYN-ACK`.
- **PMTUD Black Hole (VPN Trap):** VPN headers shrink effective MTU (< 1,500B). With `DF=1`, large packets drop; if a firewall blocks **ICMP Fragmentation Needed** (Type 3, Code 4), `ping` & `SYN` work, but large responses hang forever.
- **3 Fixes for MTU Black Holes:** (1) Allow ICMP Type 3 Code 4 in firewalls; (2) Lower VPN/interface MTU (e.g., `1400`); (3) **TCP MSS Clamping** on the VPN router.

- **Common mistakes:** Blaming "the network" when `SYN-ACK` RTT is 20 ms and `200 OK` takes 5s, or blocking *all* ICMP in a firewall (breaks Path MTU Discovery!).
- **Interview/exam one-liner:** *"Wire traces separate firewall drops (`SYN→nothing`), dead ports (`SYN→RST`), packet loss (`Dup ACKs`), slow backends (fast RTT, slow HTTP), and PMTUD black holes (small packets pass, large ones hang)."*

---

## 18. BGP & Internet-Scale Routing (Advanced)

- **AS & ASN:** An **Autonomous System (AS)** is a network under one org (e.g., Google `AS15169`, Cloudflare `AS13335`). Inside an AS → OSPF; between ASes → **BGP** (over **TCP port 179**).
- **Why not OSPF globally?** Sharing every link across 70,000+ ASes won't scale, and competing ISPs need **business-policy** routing, not blind fastest-link routing.
- **Path-Vector (`AS-PATH`):** BGP announces prefixes + the ordered list of ASNs traversed (`[AS_B, AS15169]`). **Loop prevention:** if an AS sees its *own* ASN in `AS-PATH`, it drops the announcement.
- **Transit vs. Peering:** **Transit** = paying an upstream ISP for global reach; **Peering** = two networks swapping traffic for free directly.
- **BGP Path Selection:** Business policy first (**Customer > Free Peering > Paid Transit**), then shortest **`AS-PATH`** (fewest AS hops).
- **BGP Hijacking & RPKI:** Because BGP ran on trust, announcing a more-specific prefix (`/24` over `/16` via **Longest Prefix Match**) hijacks global traffic. **RPKI** uses cryptographic certificates to verify which ASN is authorized to announce a prefix.

- **Common mistakes:** Thinking BGP picks the physically fastest route (it picks **policy/cost** first, then fewest AS hops), or forgetting why a `/24` hijack overrides a legitimate `/16` (**Longest Prefix Match**).
- **Interview/exam one-liner:** *"BGP glues 70,000+ ASes together using `AS-PATH` announcements (TCP 179), routing by business policy (Customer > Peering > Transit) before hop count, with RPKI preventing prefix hijacks."*

---

## 19. Load Balancing, Proxies & CDNs (Advanced)

- **Forward Proxy vs. Reverse Proxy:**
  - **Forward Proxy:** Sits in front of **clients** (hides client IP, filters outbound traffic).
  - **Reverse Proxy:** Sits in front of **servers** (Nginx, Cloudflare); provides 1 public IP, **TLS termination** (decrypts HTTPS once at the edge), caching, rate limiting, and load balancing.
- **L4 vs. L7 Load Balancing:**
  - **L4 (Transport):** Inspects only IP + Port, never opens the HTTP message (no TLS decryption); ultra-fast, cannot read URLs/headers, Has no idea if the request is /login, /images, or /api/pay. **Where Used:** Databases, gaming/streaming servers, raw TCP/UDP traffic, or as a super-fast front door sitting in front of L7 proxies.
  - **L7 (Application):** Terminates TLS & parses HTTP; required for routing by **URL path** (`/api` vs `/static`), headers, or cookies. **Where Used:** Websites, REST/GraphQL APIs, and microservices (Nginx, Envoy, AWS ALB, Cloudflare)
- **CDN Edge Caching:** Serves static assets from nearby **Edge PoPs** (~10 ms); only cache misses hit the **Origin** server.
- **Anycast (BGP):** Announcing the **exact same IP** (e.g., `1.1.1.1`) from 300+ cities via BGP. Each user's ISP routes to the nearest PoP, cutting latency and absorbing DDoS attacks globally.

- **Common mistakes:** Trying to route `/api` vs `/static` on the same domain with an **L4** load balancer (URL paths are inside encrypted TLS/HTTP, so you need **L7**).
- **Interview/exam one-liner:** *"Reverse proxies terminate TLS and balance load at L4 (IP/Port, fast) or L7 (HTTP/URL-aware), while CDNs use Anycast BGP and edge caching to serve users from the nearest PoP."*

---

## 20. DNS Internals & Security (Advanced)

- **Recursive vs. Authoritative:** Your laptop asks a **Recursive Resolver** (`8.8.8.8` / `1.1.1.1`), which walks: **Root Server (`.`) → TLD Server (`.com`) → Authoritative Nameserver** (domain owner).
- **Key Record Types:** `A` (IPv4) | `AAAA` (IPv6) | `CNAME` (alias) | `MX` (mail server) | `NS` (authoritative nameserver).
- **TTL & Migrations:** TTL (seconds) controls how long resolvers cache a record. Always lower `TTL` (e.g., `86400s → 60s`) at least 24h **before** migrating to a new IP so old caches expire cleanly.
- **DoT & DoH (Privacy):** **DoT** (`:853`) and **DoH** (`:443`, blends into HTTPS) encrypt DNS queries between your device and the recursive resolver so ISPs/Wi-Fi snoops can't see or spoof them.
- **DNSSEC (Authenticity):** Cryptographically signs DNS records so resolvers can verify the IP genuinely came from the domain owner (integrity/authenticity, **not** encryption).
  - *Why needed:* `Resolver ↔ Root → TLD → Authoritative` still uses unencrypted UDP `:53`, so attackers can inject fake IPs (**DNS Cache Poisoning**).
  - *How it works:* Domain signs a hash of its record with its **Private Key** (digital signature). TLD signs domain's Public Key, Root signs TLD's key (**Chain of Trust**). Resolver verifies with the Public Key—any tampered IP breaks the signature.

- **Common mistakes:** Thinking DNSSEC encrypts your queries (it only **signs** records—use DoH/DoT for encryption), or lowering TTL *at* migration time instead of 24 hours *before*.
- **Interview/exam one-liner:** *"On a cache miss, a recursive resolver walks Root → TLD → Authoritative NS; DoH/DoT encrypts the query for privacy, while DNSSEC signs records for authenticity."*

---

## 21. Wireless & Modern Real-Time Protocols (Advanced)

- **Wi-Fi CSMA/CA (Collision Avoidance):** Wireless radios can't listen while transmitting (their own signal drowns out others), so Wi-Fi listens first, waits a random backoff, sends, and waits for an explicit L2 **`ACK`**.
- **Hidden Terminal Problem:** Nodes A and C both reach Router B in the middle, but A and C can't hear each other → both transmit at once and collide at B. Fixed by **RTS/CTS** (reserving the channel via Router B).
- **WebSockets (`wss://`):** Starts as an HTTP `Upgrade` handshake, then becomes a persistent **full-duplex** TCP pipe (both sides push anytime — chat, live dashboards).
- **SSE (Server-Sent Events):** **1-way** persistent HTTP stream (Server → Client only — AI token streaming, news feeds).
- **gRPC:** Built on **HTTP/2** (multiplexing + streaming) and **Protobuf** (compact binary + fast serialization instead of text JSON) — ideal for internal **microservice-to-microservice** calls.

- **Common mistakes:** Using WebSockets for simple 1-way server-to-client streaming where **SSE** is simpler, or forgetting why Wi-Fi can't use wired **CSMA/CD** (can't hear collisions while transmitting).
- **Interview/exam one-liner:** *"Wi-Fi uses CSMA/CA (+ RTS/CTS for hidden terminals) because radios can't detect collisions while transmitting; apps use SSE for 1-way server streams, WebSockets for 2-way real-time, and gRPC (HTTP/2 + Protobuf) for fast microservice RPCs."*

---

## 22. Network Performance & Troubleshooting (Advanced)

- **Bandwidth vs. Latency:** Bandwidth = pipe width (Gbps); Latency/RTT = travel time (ms, limited by speed of light in fiber).
- **BDP (Bandwidth–Delay Product):** `BDP = Bandwidth × RTT` = bytes needed in flight to saturate the link (e.g., `100 Mbps × 80 ms = 1 MB`).
- **TCP Window Scaling:** If `rwnd` is capped at 64 KB on a high-BDP link, the sender pauses waiting for ACKs instead of filling the pipe. Window Scaling allows > 64 KB windows.
- **Bufferbloat:** Oversized **router** buffers queue packets instead of dropping a few → TCP sees zero packet loss, keeps raising `cwnd`, and traps real-time traffic (Zoom/games) in a 500 ms+ queue. Fixed by Smart Queue Management (`fq_codel` / `CAKE`).
- **Bottom-Up Debugging (L1 → L7):**
  1. `ping 127.0.0.1` (local OS stack)
  2. `ping <router_IP>` (LAN / Wi-Fi / ARP / DHCP)
  3. `ping 8.8.8.8` + `traceroute` (ISP routing, bypasses DNS)
  4. `nslookup <domain>` (DNS resolution)
  5. `curl -v` / `tcpdump` (port `SYN-ACK` vs `RST`, TLS cert, HTTP `2xx`/`4xx`/`5xx`)

- **Common mistakes:** Upgrading bandwidth when the real bottleneck is **high latency + small TCP window (BDP)** or **DNS**, or thinking larger router buffers always improve performance (**Bufferbloat**!).
- **Interview/exam one-liner:** *"To saturate a link, TCP's window must cover `BDP = Bandwidth × RTT`; oversized router buffers cause Bufferbloat by hiding packet loss from TCP; debug bottom-up from loopback → gateway → raw IP → DNS → app."*
