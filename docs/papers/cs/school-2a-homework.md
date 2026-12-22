# School homework: Eduqas A level Computer Science 2A, weeks 7 and 11

Two school homework papers (not Eduqas papers, no mark scheme). They show what Leith's school is covering in
Component 2 style and the cumulative retrieval questions it sets. Answers below are worked by Claude, not official.
Use them for teaching and to check what the school expects; twin real Eduqas questions for the bank, not these.

---

## Week 7 homework: Parallel processing, secondary storage, cumulative retrieval (70 marks)

| Q | Topic | Marks | Notes and worked answers |
|---|---|---|---|
| 1 | Amdahl: 6 h on one processor, 75% split over 4 processors | 3 + 4 | (a) $1.5 + 4.5/4 = 2.625$ h = **2 h 37.5 min** (2 h 37 min 30 s). (b) serial part fixed, overheads of sharing and communication, so no proportional gain (real 2024 C2 report: name the linear fraction as the main limit). |
| 2 | Hospital modelling moved to parallel processing | 6 + 4 | (a) three limiting factors: serial fraction, communication and synchronisation overhead, problem not divisible. (b) two development disadvantages: harder to design and debug, needs specialist languages and skills. |
| 3 | Storage for video editing, film distribution, archive | 9 | SSD or fast HDD for editing; Blu-ray (optical, read-only) for distribution; tape or high capacity HDD for archive, each justified (3 each). |
| 4 | Why secondary storage; optical discs; SSD vs HDD | 3 + 4 + 4 | Non-volatile, larger and cheaper per GB; laser reads pits and lands as reflection changes; SSD faster access and more durable (no moving parts). |
| 5 | 8-bit two's complement | 3 + 3 | (a) $-69 = -128 + 59$ → **10111011**. (b) 10011101 = $-128 + 29$ = **−99**. |
| 6 | Reference vs value parameter | 3 | Reference passes the address so the caller's variable is updated; value only a copy. |
| 7 | Non-standardised language for long-lived multi-platform software | 4 | Two risks: compilers may not exist or differ on each platform (portability); hard to find programmers or support later (maintenance). |
| 8 | Cache memory | 4 | Small fast memory near the CPU holding recently or frequently used data and instructions, fewer slow RAM accesses. |
| 9 | Unclear requirements: investigation and methodology | 4 + 4 | Interviews, questionnaires, observation, document inspection; recommend agile (prototypes, iterations, user feedback). |
| 10 | Discuss whether more processors improve big data performance | 8 | Benefits (divide the data, speed-up) vs limits (Amdahl, overheads, cost, diminishing returns). |

## Week 11 homework (revised): Internet, search engines, safety-critical systems, cumulative retrieval (73 marks)

| Q | Topic | Marks | Notes and worked answers |
|---|---|---|---|
| 1 | Search engine discovery, indexing and ranking | 5 + 4 | Crawlers follow links, pages parsed and stored in an index of keywords; ranking by relevance, links in (PageRank), freshness, location. 2022 C2 Q8 tested search engines. |
| 2 | Internet vs intranet; two internet applications | 4 + 4 | Intranet private to the organisation behind a firewall; e.g. email, VoIP, forums (Oct 2021 C2 Q9). |
| 3 | Hospital drug-delivery: safety-critical | 3 + 8 | Failure could cause injury or death; four measures: redundancy, fail-safe design, rigorous testing and formal verification, alarms, human override, validation of doses. |
| 4 | Fail-safe vs fail-operational; fault tolerance | 4 + 3 | Fail-safe stops in a safe state (lift brakes); fail-operational keeps running (aircraft control); fault tolerance via redundant components and voting. |
| 5 | Expert system for machinery faults | 4 + 4 | Knowledge base of facts and rules; inference engine applies rules to the answers. Advantage: consistent, always available; limitation: no common sense, cannot adapt (2024 C2 report: name these limits). |
| 6 | Time and frequency division multiplexing | 4 + 2 | TDM gives each stream a time slot in turn on the full bandwidth; FDM gives each a frequency band at the same time. |
| 7 | 2.4 GB at 80 Mbps, 1000 conversion | 4 | $2.4 \times 10^9 \times 8 = 1.92 \times 10^{10}$ bits; $\div 8 \times 10^7$ = **240 s**. Convert bytes to bits (2023 C2 report: very few did). |
| 8 | Routing cost | 4 | Lowest total cost route; factors: bandwidth, distance or hops, congestion, reliability, monetary cost. |
| 9 | 8-bit two's complement | 3 + 3 | (a) $-107 = -128 + 21$ → **10010101**. (b) 11001101 = $-128 + 77$ = **−51**. |
| 10 | Driverless trains: fail-safe, fail-operational, fault tolerant | 10 | Braking and signalling fail-safe; non-critical systems (air conditioning, displays) fail-operational; redundant controllers and sensors with voting for fault tolerance. |
