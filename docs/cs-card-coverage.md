# Which cards cover each line of the spec

Eduqas A level Computer Science, Component 2 first because it is the February mock. The lines are in our own words. Each id is a card in `play/`.
J is recognise, Q is recall and K is use. When you add or remove a card, change its line here.

Computer architecture, Networks and Data representation have Learn screens and have been checked card by card (31 December 2026) against the paper breakdowns, examiner report notes and spec list in `docs/`. The original specification, papers and mark schemes are not in this repo, so they were not checked against those.

## Question types

What the papers ask, and the card that asks it the same way. The aim is full marks on every recall, describe and explain question, so that only the
hard problem solving can lose any. Taken from the breakdowns in `docs/papers/cs/` (2019, 2020, 2021, 2023, the specimen, the 2026 report and the
school homework). Papers kept for timed practice are left out on purpose, so a type that only they ask is not listed.

### Computer architecture

| Asked | Marks | Cards |
|---|---|---|
| Describe the fetch stage, or how an instruction is executed | 2 to 3 | `cs-fetch`, `cs-store-cycle`, `cs-branch-cycle` |
| Name registers and give the role of each | 6 | `cs-pc`, `cs-mar`, `cs-mdr`, `cs-cir`, `cs-accumulator`, `cs-status-register` |
| Trace registers, with a bitwise instruction | 4 | `cs-asm-regtrace`, `cs-xor-trace` |
| Write an assembly program | 4 to 6 | `cs-asm-write`, `cs-asm-if`, `cs-asm-readings`, `cs-asm-validate`, `cs-asm-sequence`, `cs-asm-attempts`, `cs-asm-reg-loop`, `cs-asm-reg-count` |
| Change a program to test something else | 2 | `cs-asm-change` |
| Rewrite lines so they can run in parallel | 2 | `cs-parallel-rewrite` |
| Work out a run time, or fill in a speed-up table | 2 to 3 | `cs-amdahl-time`, `cs-speedup` |
| Discuss a speed-up table, or say why the gain is limited | 3 to 4 | `cs-speedup-discuss`, `cs-cores-limit` |
| Why a job needs a lot of processing power | 2 | `cs-render-why`, `cs-gpu` |
| Drawbacks of developing parallel software | 4 | `cs-parallel-develop` |
| Discuss whether more processors help (essay) | 8 | `cs-modern-cpu-plan` for the points. A full essay is not a card |
| How cache works | 4 | `cs-cache`, `cs-cache-size` |
| Volatile memory | 2 | `cs-volatile` |
| Magnetic against solid state, and how optical discs are read | 4 | `cs-hdd-ssd`, `cs-optical` |
| Why secondary storage is needed | 3 | `cs-why-secondary` |
| Recommend storage for a job and justify it | 3 | `cs-storage-justify`, `cs-drive-choice` |
| QR codes: advantages, and other uses | 3 and 4 | `cs-qr`, `cs-qr-uses` |

### Networks

| Asked | Marks | Cards |
|---|---|---|
| Describe the functions of a switch, a router, a multiplexer | 3 each | `cs-kit-roles`, `cs-router-switch`, `cs-multiplexer` |
| Why multiplexing is needed, its kinds, and a disadvantage | 2 to 6 | `cs-mux-why`, `cs-tdm-fdm`, `cs-mux-drawback` |
| Describe serial and parallel transmission, with a use of each | 4 | `cs-serial-parallel` |
| Simplex, half duplex and full duplex | 3 | `cs-duplex`, `cs-duplex-choose` |
| How collisions happen and are dealt with, and why a ring avoids them | 3 to 4, 2 | `cs-csma`, `cs-ring`, `cs-wireless-protocol` |
| The roles of TCP and IP, the handshake, and what happens to the packets | 2, 4 | `cs-tcp-ip-roles`, `cs-handshake`, `cs-tcp-file` |
| Why protocols matter | from the 2023 report | `cs-protocol-what`, `cs-standards`, `cs-tcpip-use` |
| Name a protocol or say what it does: HTTP, FTP, SMTP, IMAP, DHCP, UDP | 1 to 4 | `cs-name-protocol`, `cs-http-https`, `cs-ftp`, `cs-smtp-imap`, `cs-dhcp`, `cs-tcp-udp` |
| Work out link costs, then the lowest cost route | 2 + 1, or 4 | `cs-link-costs`, `cs-cost-route` |
| What makes one route better than another | 4 | `cs-route-factors`, `cs-routing-table` |
| Transfer time, with 1024 for bytes and 1000 for bits | 4 | `cs-transfer` |
| Upload time with an overhead for each file, then choose a provider and justify it | 6 + 2 | `cs-cloud-upload`, `cs-provider-justify` |

### Data representation

| Asked | Marks | Cards |
|---|---|---|
| Convert hexadecimal to 8 bit binary and add, showing carries | 4 | `cs-bin-add`, `cs-convert` |
| Two's complement: demonstrate a sum, or add a negative hexadecimal number | 2 to 4 | `cs-twos-add`, `cs-twos-subtract` |
| Describe how a two's complement number is made, with an example | 2 | `cs-twos-how`, `cs-neg-16` |
| Read or write sign and magnitude | 1 | `cs-sign-magnitude`, `cs-sign-vs-twos` |
| Add in hexadecimal, and say why it is used | 2 | `cs-hex-add`, `cs-why-hex` |
| Multiply or divide with a shift, and what goes wrong when bits are lost | 1 to 2 | `cs-left-shift` |
| Complete a table for an arithmetic shift right | 3 | `cs-arith-right`, `cs-logical-arith` |
| Denary to floating point, and back | 3 to 4 | `cs-fp-encode`, `cs-fp-encode-neg`, `cs-fp-decode`, `cs-fp-decode-neg` |
| The effect of changing how the bits are split | 2 | `cs-mantissa-exponent` |
| Floating point against integer | 2 | `cs-float-tradeoff`, `cs-int-float` |
| Why some numbers can't be stored exactly, with an example | 3 | `cs-not-exact` |
| The closest value that can be stored, and its errors | 3 + 3 | `cs-nearest-stored`, `cs-trunc-round` |
| Explain normalising, overflow, underflow, truncating and rounding | 2 to 3 | `cs-why-normalise`, `cs-overflow`, `cs-underflow`, `cs-trunc-vs-round` |

### Operating systems

| Asked | Marks | Cards |
|---|---|---|
| The purpose of an operating system | 9 | `cs-plan-os`, and one card for each job of the kernel |
| Batch and real time transaction processing, with uses | 6 | `cs-modes-describe`, `cs-modes`, `cs-modes-choose` |
| Real time control and real time transaction processing, with uses | 6 | `cs-modes-describe` |
| How a stock system works in real time | 4 | `cs-stock-control` |
| Multitasking against multiprogramming | 4 | `cs-multitasking` |
| How multiprogramming works, using its terms | 4 | `cs-multiprog-how` |
| What interrupts are, hardware and software examples, priorities | 7 | `cs-interrupt-why`, `cs-interrupt-types`, `cs-interrupt`, `cs-interrupt-priority` |
| Two interrupts with different priorities during a task | 4 | `cs-interrupt-nested` |
| Purpose and process of scheduling | 4 | `cs-cpu-scheduling` |
| High-level scheduling with the three states, time slicing and polling | 7 | `cs-high-level-sched`, `cs-process-states`, `cs-time-slice-poll` |
| A disadvantage of priority scheduling, and the cure | 4 | `cs-starve` |
| Purpose of partitions, and fixed, variable and dynamic | 4 | `cs-partition-need`, `cs-partitions` |
| Partitioning as an essay, with what goes wrong | 9 | `cs-plan-partition`, `cs-mem-fragmentation` |
| Buffering, and why two buffers | 4 | `cs-buffer`, `cs-double-buffer` |
| Virtual memory | 6 | `cs-virtual-memory` |
| Robots: a use, gains for customers, problems for the firm | 6 | `cs-robots` |
| CAD: the computer's role, and benefits | 2 to 3 | `cs-cad` |
| Uses of animation outside entertainment | 4 | `cs-animation-uses` |
| Features of an expert system | 5 | `cs-expert-limits`, `cs-expert-parts` |
| Strengths and limits of an expert system in a setting | 4 | `cs-expert-limits`, `cs-expert-use` |
| Safety critical: meaning, measures, fail-safe against fail-operational | 3 to 8 | `cs-safety-critical`, `cs-safety-measures`, `cs-fail-safe` |
| An automated plant: how it runs and its security | 13 | `cs-plan-automated` |
| How a search engine finds, indexes and ranks | 5 + 4 | `cs-search-engine` |
| Email, forums and VoIP | 9 | `cs-email`, `cs-forum`, `cs-voip` |
| Internet against intranet | 4 | `cs-intranet` |
| An internet policy, or the effects of the internet | 9 | `cs-plan-policy`, `cs-plan-internet` |

A plan card is marked out of 8 points. It checks that the content is there, not how well an essay is written.

### Cyber security

| Asked | Marks | Cards |
|---|---|---|
| Good and bad points of symmetric and asymmetric encryption, with a situation for each | 8 | `cs-enc-proscons`, `cs-sym-asym`, `cs-sym-why` |
| Encrypt and decrypt with a power and MOD | 2 + 2 | `cs-mod-encrypt` |
| Diffie-Hellman: the sums, then the purpose and process | 2 + 4 | `cs-dh-calc`, `cs-dh-process` |
| Encrypt with XOR | 2 | `cs-xor-encrypt` |
| Say what a cipher algorithm does | 3 | `cs-cipher-code` |
| Explain one output of a cipher, with the wrap round | 3 | `cs-cipher-code`, `cs-caesar` |
| Dangers of holding personal data | 4 | `cs-data-dangers` |
| Malicious and accidental damage | 2 | `cs-malicious` |
| Effects of cyber attacks, and measures | 9 | `cs-plan-attacks`, `cs-malware-protect`, `cs-attack-kinds` |
| A security report for a business | 11 | `cs-plan-hotel`, `cs-clerical`, `cs-access-levels`, `cs-password-rules` |
| Penetration testing and white hat hackers | part of 13 | `cs-pen-test`, `cs-hats` |

Backup types and the backup essay have their own cards in Component 1: `cs-c1-backup-types` and `cs-c1-plan-backup`.

### Hash tables

| Asked | Marks | Cards |
|---|---|---|
| Describe a hash table, with an example | 4 | `cs-c1-key-value`, `cs-hash-collision` |
| Purpose of a hashing algorithm | 2 | `cs-hash-purpose` |
| Work out where two keys go, using the codes in the question | 4 | `cs-hash-ascii` |
| Two ways to store keys that clash | 2 | `cs-hash-collision`, `cs-hash-search` |
| Why a hash does not suit a file, then a better one | 1 + 3 + 2 | `cs-hash-bad`, `cs-hash-better`, `cs-good-hash` |
| Middle or last digits of a square | 2 + 2 | `cs-mid-square`, `cs-last-digits` |

Direct access files, overflow areas and reorganising are in Databases and SQL.

## Component 2

### 1 Hardware and communication

| Spec line | Cards |
|---|---|
| The main parts of a computer and how they communicate | `cs-alu` QK, `cs-cu` Q, `cs-pc` JQK, `cs-mar` QK, `cs-mdr` QK, `cs-cir` QK, `cs-accumulator` QK, `cs-buses` JQK, `cs-vn-diagram` JQ, `cs-status-register` JQK |
| Von Neumann and other current architectures | `cs-vn-diagram` JQ, `cs-bottleneck` JQK, `cs-harvard` JQK, `cs-gpu` JQK, `cs-cores` QK, `cs-wider-word` JQK, `cs-clock-speed` QK |
| Types of memory and caching | `cs-ram-rom` JQK, `cs-memory-levels` JQK, `cs-cache` JQK, `cs-cache-size` Q, `cs-volatile` JQ, `cs-address-bits` JQK |
| Parallel processing and what limits it | `cs-cores-limit` JQ, `cs-parallel-lines` K, `cs-gpu` JQK, `cs-multicore-office` Q, `cs-modern-cpu-plan` JQ, `cs-parallel-rewrite` JQ, `cs-render-why` JQK, `cs-parallel-develop` JQK |
| Run times before and after a program is made parallel | `cs-amdahl-time` JQK, `cs-speedup` JQK, `cs-speedup-discuss` JQ |
| The fetch-execute cycle, with the registers and memory | `cs-fetch` JQK, `cs-fetch-trace` JQ, `cs-store-cycle` JQK, `cs-branch-cycle` JQK, `cs-pc` JQK, `cs-mar` QK, `cs-mdr` QK, `cs-cir` QK |
| Writing and following simple assembly programs | `cs-asm-what` JQ, `cs-asm-why` QK, `cs-asm-ldasta` JQK, `cs-asm-branch` QK, `cs-asm-dat` JQK, `cs-asm-mov` JQK, `cs-asm-compare` JQK, `cs-asm-countloop` JQK, `cs-asm-rogueloop` JQ, `cs-asm-trace` JQK, `cs-asm-regtrace` JQK, `cs-asm-change` K, `cs-asm-write` JQK, `cs-asm-if` JK, `cs-asm-readings` JK, `cs-asm-validate` JK, `cs-asm-sequence` JK, `cs-asm-attempts` JK, `cs-asm-reg-loop` JK, `cs-asm-reg-count` JK, `cs-xor-trace` JQK |
| Current input and output methods and devices | `cs-qr` JQ, `cs-rfid` JQK, `cs-touchscreen` JQK, `cs-device-pick` K, `cs-output-pick` K, `cs-qr-uses` JQK |
| How they are used and which suits a job | `cs-device-pick` K, `cs-output-pick` K, `cs-rfid` JQK, `cs-touchscreen` JQK |
| Voice command, dictation and voice print | `cs-voice-kinds` JQ, `cs-voice-command` JQK |
| How suitable a voice system is | `cs-voice-proscons` JQ, `cs-voice-suit` K |
| Comparing secondary storage devices | `cs-hdd-ssd` JQ, `cs-optical` QK, `cs-drive-choice` K, `cs-flash-card` JQK, `cs-why-secondary` JQK, `cs-storage-justify` JQ |
| Fragmentation and defragmentation | `cs-defrag` JQK |
| Networks and how they exchange data | `cs-lan-wan` JQK, `cs-router-switch` JQK, `cs-switching` JQK, `cs-packet` JQK, `cs-kit-roles` JQK |
| Why networking standards matter | `cs-standards` JQ, `cs-tcpip-use` JQ, `cs-why-layers` JQ, `cs-protocol-what` JQK |
| Protocols: HTTP, FTP, SMTP, IMAP, DHCP, TCP/IP, UDP and wireless | `cs-http-https` JQK, `cs-ftp` JQ, `cs-smtp-imap` JQK, `cs-dhcp` JQK, `cs-tcp-ip-roles` JQK, `cs-tcp-udp` JQK, `cs-tcpip-layers` JQK, `cs-wireless-protocol` JQK, `cs-name-protocol` JQ, `cs-tcp-file` JQK |
| Handshaking | `cs-handshake` JQK, `cs-page-journey` JQK |
| Uses that need portable devices to connect to a network | `cs-portable-uses` JQK, `cs-usb-bluetooth` JQ, `cs-byod-risks` JQ |
| Wireless hardware and technologies | `cs-wireless-kit` JQK, `cs-wireless-choice` K, `cs-wireless-secure` JQK, `cs-usb-bluetooth` JQ |

### 2 Data transmission

| Spec line | Cards |
|---|---|
| Serial and parallel transmission | `cs-serial-parallel` JQK |
| Simplex, half duplex and full duplex | `cs-duplex` JQK, `cs-duplex-choose` K |
| Multiplexing and switching | `cs-multiplexer` JQK, `cs-mux-drawback` JQ, `cs-tdm-fdm` JQK, `cs-switching` JQK, `cs-router-switch` JQK, `cs-mux-why` JQ, `cs-kit-roles` JQK |
| What a packet holds | `cs-packet` JQK |
| Collisions, how they are found and dealt with | `cs-csma` JQK, `cs-ring` JQ, `cs-wireless-protocol` JQK |
| Routing | `cs-ip-mac` JQK, `cs-router-switch` JQK, `cs-routing-table` JQK |
| Transfer rates | `cs-transfer` JQK, `cs-real-rate` JQ, `cs-cloud-upload` JQK, `cs-provider-justify` JQ |
| Lowest cost routes | `cs-cost-route` JQK, `cs-routing-table` JQK, `cs-link-costs` JQK, `cs-route-factors` JQK |
| The internet as a worldwide network | `cs-lan-wan` JQK, `cs-dns` JQK, `cs-backbone` JQK, `cs-page-journey` JQK |

### 3 Data representation and data types

| Spec line | Cards |
|---|---|
| Bit, byte and word | `cs-bit-byte-word` JQK |
| Binary and hexadecimal | `cs-why-hex` JQK, `cs-hex-add` JQK, `cs-bin-add` JQK, `cs-convert` JQK |
| How characters and numbers are stored | `cs-types-storage` JQ, `cs-text-storage` JQK, `cs-unicode` JQK |
| Character sets | `cs-unicode` JQK, `cs-text-storage` JQK, `cs-charset-what` JQK |
| Data types and choosing one | `cs-types-storage` JQ, `cs-type-choice` JK |
| How much storage data needs | `cs-text-storage` JQK, `cs-record-position` QK, `cs-types-storage` JQ |
| Binary addition | `cs-bin-add` JQK, `cs-twos-add` JQK |
| Two’s complement, and sign and magnitude | `cs-twos-add` JQK, `cs-twos-subtract` JQK, `cs-neg-16` JQK, `cs-int-range` JQK, `cs-sign-magnitude` JQK, `cs-sign-vs-twos` JQK, `cs-twos-how` JQK |
| What floating point is and when it is used | `cs-fixed-point` JQK, `cs-fixed-float` JQK, `cs-why-normalise` JQK, `cs-is-normalised` Q, `cs-mantissa-exponent` QK |
| Integer against floating point | `cs-int-float` JQK, `cs-fixed-float` JQK, `cs-float-tradeoff` JQK |
| Converting between denary and floating point | `cs-fp-encode` JQK, `cs-fp-decode` JQK, `cs-fp-decode-neg` JQ, `cs-fp-encode-neg` JQ |
| Truncation, rounding and accuracy | `cs-trunc-round` JQK, `cs-trunc-vs-round` JQ, `cs-nearest-stored` JQ, `cs-not-exact` JQK |
| Logical and arithmetic shifts | `cs-left-shift` JQK, `cs-arith-right` JQK, `cs-logical-arith` JQK |
| Shifts inside algorithms | `cs-bitmap-shift` JQK, `cs-shift-code` JQK |
| Overflow and underflow | `cs-overflow` JQK, `cs-underflow` JQK |

### 4 Organisation and structure of data

| Spec line | Cards |
|---|---|
| What files are for | `cs-file-purpose` QK |
| Records and fields | `cs-records` JQ, `cs-design-record` QK, `cs-file-purpose` QK |
| How files are created, organised, updated and processed | `cs-file-orgs` JQK, `cs-master-update` JQK, `cs-process-io` JQ, `cs-update-chart` J |
| Fixed and variable length fields and records | `cs-records` JQ, `cs-why-fixed` Q, `cs-record-position` QK |
| Designing files and records for a job | `cs-design-record` QK, `cs-type-choice` JK |
| Master and transaction files | `cs-master-trans` QK, `cs-master-update` JQK, `cs-update-chart` J, `cs-seq-update` JQK |
| Sequential, indexed sequential and direct access | `cs-file-orgs` JQK, `cs-multi-index-why` Q, `cs-direct-file` Q, `cs-index-add` JQ |
| Serial and sequential files | `cs-serial-seq` QK |
| Writing algorithms to search and update sequential files | `cs-seq-search` JQ, `cs-seq-update` JQK |
| What hashing is for | `cs-hash-purpose` JQ, `cs-direct-file` Q, `cs-hash-ascii` JQK, `cs-hash-search` JQK, `cs-hash-collision` JQK |
| Comparing hashing algorithms | `cs-hash-bad` JQ, `cs-hash-better` JQK, `cs-good-hash` JQK, `cs-mid-square` JQK, `cs-last-digits` JQ |
| Multi-level indexes | `cs-multi-index-why` Q, `cs-multi-index-trace` K, `cs-index-add` JQ |
| Overflow areas and reorganising | `cs-overflow-area` QK, `cs-reorganise` Q |
| Backups, generations of files and transaction logs | `cs-gfs` JQK, `cs-trans-log` Q, `cs-backup-archive` QK |
| Archiving | `cs-backup-archive` QK |

### 5 Databases and distributed systems

| Spec line | Cards |
|---|---|
| Consistency, redundancy and independence | `cs-consistency` Q, `cs-redundancy` QK, `cs-independence` QK |
| Relational databases against other systems | `cs-relational-vs-other` QK, `cs-why-relational` Q |
| Organisation of a relational database and 1NF to 3NF | `cs-nf-rules` JQK, `cs-first-nf` K, `cs-3nf` JK |
| Restructuring data into 3NF | `cs-normalise` QK, `cs-design-3nf` JQK, `cs-3nf` JK |
| Entity relationship modelling | `cs-erd` QK, `cs-many-to-many` QK, `cs-design-3nf` JQK |
| Primary keys, foreign keys and indexes | `cs-primary-key` QK, `cs-foreign-key` QK, `cs-composite-key` QK, `cs-secondary-key` Q, `cs-ref-integrity` QK, `cs-index` QK |
| User views | `cs-user-views` Q |
| Turning stored data into useful information | `cs-data-to-info` Q |
| Validation and verification | `cs-valid-verif` JQK, `cs-valid-choose` JK |
| What query languages are for | `cs-query-language` QK |
| SQL: SELECT, FROM, WHERE and SELECT * | `cs-sql-select` QK, `cs-sql-read` QK, `cs-sql-error` K, `cs-sql-quotes` JK |
| SQL: AND, OR, IN and brackets | `cs-sql-two-cond` QK, `cs-sql-or` JQK, `cs-sql-not-in` QK, `cs-sql-sub` QK |
| SQL: = > >= < <= and <> | `cs-sql-select` QK, `cs-sql-two-cond` QK, `cs-sql-dates` QK |
| SQL: ORDER BY and GROUP BY | `cs-sql-order` QK, `cs-sql-group` JQK |
| SQL: sub queries and two tables | `cs-sql-sub` QK, `cs-sql-which-field` JQK, `cs-sql-join` JQK, `cs-sql-not-in` QK |
| SQL: INSERT INTO and UPDATE, and also DELETE | `cs-sql-insert` QK, `cs-sql-update` JQK, `cs-sql-delete` JQK |
| SQL: CREATE TABLE, PRIMARY KEY, NOT NULL and data types | `cs-sql-create` JQK, `cs-sql-notnull` JQK |
| The DBMS and the data dictionary | `cs-dbms` Q, `cs-data-dictionary` QK |
| Big Data, predictive analytics, warehousing and mining | `cs-big-data` QK, `cs-predictive` Q, `cs-unstructured` JQ, `cs-warehouse-mining` QK, `cs-plan-bigdata` Q |
| Distributing data and processing | `cs-distributed-what` QK, `cs-distributed-pros` Q |
| Distributed databases and their benefits | `cs-distributed-db` QK |

### 6 The operating system

| Spec line | Cards |
|---|---|
| Managing devices, processes, memory protection and backing store | `cs-kernel-device` JQK, `cs-kernel-process` JQ, `cs-kernel-memory` JQK, `cs-kernel-store` JQK |
| The operating system as an interface | `cs-plan-os` JQ, `cs-interfaces` JQ |
| Directories and file attributes | `cs-directories` JQK |
| Utility software | `cs-utilities` JK, `cs-utility-describe` JQ |
| Batch, real time control and real time transaction processing | `cs-modes` JQ, `cs-stock-control` JQ |
| Which jobs suit each mode | `cs-modes-choose` JK, `cs-modes-describe` JQK |
| Batch, single user, multi-user, multitasking and multiprogramming systems | `cs-multitasking` JQ, `cs-os-type` JK, `cs-embedded-os` JQK, `cs-multiprog-how` JQK |
| Interfaces for a range of users and places | `cs-interfaces` JQ, `cs-interface-choice` JK |
| What causes interrupts | `cs-interrupt-types` JQ, `cs-interrupt-why` JQK |
| How interrupts are handled, and their priorities | `cs-interrupt` JQK, `cs-interrupt-nested` JK, `cs-interrupt-priority` JQ |
| Partitioning main memory | `cs-partitions` JQK, `cs-mem-fragmentation` JQK, `cs-paging-seg` JQK, `cs-virtual-memory` JQK, `cs-partition-need` JQK, `cs-plan-partition` JQ |
| Data transfer and buffers | `cs-buffer` JQ, `cs-spooling` JQ |
| Buffering and double buffering | `cs-buffer` JQ, `cs-double-buffer` JQ |
| High-level scheduling, job priorities and allocating the processor and devices | `cs-high-level-sched` JQK, `cs-cpu-scheduling` JQK, `cs-round-robin` JQK, `cs-sjf` JQK, `cs-mlfq` JQK, `cs-starve` JQK |
| The three states of a process | `cs-process-states` JQ, `cs-name-state` JK |
| Time slicing, polling and threading | `cs-time-slice-poll` JQ, `cs-polling` JQ, `cs-threading` JQK, `cs-round-robin` JQK |

### 7 The need for different types of software

| Spec line | Cards |
|---|---|
| Open source, bespoke and off the shelf | `cs-open-source` JQK, `cs-bespoke` JQK |
| Safety critical systems | `cs-safety-critical` JQ, `cs-fail-safe` JQ, `cs-safety-measures` JQK |
| Weather forecasting, CAD, robotics, graphics and animation | `cs-weather` JQK, `cs-supercomputer` JQK, `cs-cad` JQK, `cs-robots` JQK, `cs-animation-uses` JQK |
| Control systems and automation | `cs-control-loop` JQ |
| Gains and costs of automation | `cs-automation` JQ, `cs-plan-automated` JQ |
| What expert systems are for | `cs-expert-parts` JQK, `cs-expert-use` JQ, `cs-expert-limits` JQK |
| Their effect on professions and the community | `cs-expert-effects` JQK |
| Search engines | `cs-search-engine` JQK |
| Common internet applications | `cs-email` JQ, `cs-forum` JQ, `cs-voip` JQK, `cs-intranet` JQK, `cs-online-shop` JQK |
| Effects of the internet | `cs-plan-internet` JQ, `cs-plan-policy` JQ, `cs-online-shop` JQK |

### 8 Data security and integrity

| Spec line | Cards |
|---|---|
| Integrity when data is updated online | `cs-lost-update` JQK, `cs-double-booking` Q |
| Dangers of holding personal data | `cs-data-dangers` JQ |
| Clerical procedures, access levels, passwords and write protection | `cs-clerical` JQ, `cs-access-levels` JQK, `cs-password-rules` JQK, `cs-two-factor` JQK, `cs-write-protect` JQK, `cs-firewall` JQK |
| Why cryptography is needed | `cs-crypto-why` JQK, `cs-sym-why` JQ, `cs-update-check` JQ |
| Cryptography techniques | `cs-sym-asym` JQK, `cs-enc-proscons` JQ, `cs-sym-steps` JQ, `cs-asym-steps` JQK, `cs-digital-signature` JQK, `cs-dh-process` JQK, `cs-password-hash` JQK |
| Following a cryptography algorithm | `cs-cipher-code` JQK, `cs-caesar` JQK, `cs-mod-encrypt` JQK, `cs-dh-calc` JQK, `cs-xor-encrypt` JQK |
| Comparing the strength of techniques | `cs-cipher-strength` JQK |
| Biometrics and where they are used | `cs-biometrics` JQ |
| Gains and drawbacks of biometrics | `cs-biometric-compare` JQK, `cs-biometric-objections` JQ |
| Problems of capturing, storing and processing biometric data | `cs-biometric-steps` JQ, `cs-biometric-problems` JQK |
| Threats | `cs-malicious` JQ, `cs-attack-kinds` JQK, `cs-phishing` JQK |
| Contingency planning | `cs-contingency` JQK, `cs-dr-options` JQK, `cs-backup-plan` JQ |
| Malicious and accidental damage | `cs-malicious` JQ |
| Malware and how it gets in | `cs-malware-types` JQK, `cs-malware-entry` JQK, `cs-malware-protect` JQK, `cs-byod-risks` JQ, `cs-byod-measures` JQ, `cs-plan-attacks` JQ |
| Black hat and white hat hacking, and penetration testing | `cs-hats` JQK, `cs-pen-test` JQ, `cs-plan-hotel` JQ |

## Component 1

### 1 Data structures

| Spec line | Cards |
|---|---|
| Arrays of up to three dimensions | `cs-c1-array-read` QK, `cs-c1-array-bounds` QK, `cs-c1-array-why` Q, `cs-c1-array-code` QK |
| Records | `cs-c1-array-record` JQ, `cs-c1-record-code` JQK |
| Stacks and queues, with pointers and arrays | `cs-c1-stack-trace` QK, `cs-c1-push-pop` JQK, `cs-c1-stack-overflow` QK, `cs-c1-queue-trace` QK, `cs-c1-enqueue` JQK |
| Linked lists, with pointers and arrays | `cs-c1-ll-node` JQ, `cs-c1-ll-insert` JK, `cs-c1-ll-delete` QK, `cs-c1-ll-array` QK, `cs-c1-ll-code` QK |
| Trees, with pointers and arrays | `cs-c1-tree-build` QK, `cs-c1-tree-array` QK, `cs-c1-tree-delete` JQK, `cs-c1-tree-code` QK |
| Hash tables | `cs-c1-key-value` JQK, `cs-c1-hash-update` JQK |
| Choosing a structure | `cs-c1-pick-structure` JK, `cs-c1-stack-or-queue` JK |

### 2 Logical operations

| Spec line | Cards |
|---|---|
| Truth tables for AND, OR, NOT, XOR, NAND and NOR | `cs-c1-truth-table` QK, `cs-c1-name-gate` JK, `cs-c1-expression-table` QK |
| Clearing registers, masking and encryption | `cs-c1-mask` QK, `cs-c1-set-clear` JQ, `cs-c1-xor-key` QK |
| Simplifying with identities and De Morgan | `cs-c1-identities` JQK, `cs-c1-de-morgan` QK, `cs-c1-which-law` JQK, `cs-c1-bool-spot` K, `cs-c1-bool-first` J |

### 3 Algorithms and programs

| Spec line | Cards |
|---|---|
| Algorithms, pseudocode and flowcharts | `cs-c1-algorithm` Q, `cs-c1-flowchart` J, `cs-c1-flow-to-code` Q |
| Variables and constants | `cs-c1-var-const` QK |
| Self-documenting names, comments and layout | `cs-c1-self-doc` Q, `cs-c1-improve-code` K |
| Scope and lifetime | `cs-c1-scope-life` JQ, `cs-c1-scope-trace` K |
| Procedures, parameters and return values | `cs-c1-by-value` QK, `cs-c1-param-trace` JK, `cs-c1-function-code` QK |
| Recursion | `cs-c1-rec-trace` QK, `cs-c1-rec-needs` QK, `cs-c1-rec-loop` QK, `cs-c1-rec-code` QK |
| DIV and MOD | `cs-c1-divmod` QK, `cs-c1-divmod-what` Q, `cs-c1-digits-code` QK |
| Validation and verification in a program | `cs-c1-validate-code` JQK |
| How sorts work, and comparing them | `cs-c1-name-sort` JK, `cs-c1-bubble-pass` QK, `cs-c1-insertion-pass` QK, `cs-c1-quick-split` JQK, `cs-c1-sort-compare` Q, `cs-c1-why-sorts` QK |
| Linear and binary searches, and when each is suitable | `cs-c1-linear-binary` QK, `cs-c1-binary-trace` K |
| Shortest path algorithms | `cs-c1-shortest` QK |
| Big O of sorts and searches | `cs-c1-bigo-table` JQ, `cs-c1-bigo-graph` JQ, `cs-c1-bigo-double` JK, `cs-c1-bigo-memory` QK |
| Working out and comparing the Big O of an algorithm | `cs-c1-bigo-code` K, `cs-c1-bigo-count` QK |
| Writing sorts and searches | `cs-c1-code-bubble` JQK, `cs-c1-code-insertion` JQK, `cs-c1-code-quick` JQK, `cs-c1-code-binary` JQK, `cs-c1-code-linear` JQK |
| Sequence, selection and repetition | `cs-c1-constructs` QK, `cs-c1-which-loop` JK, `cs-c1-loop-bug` K |
| Counts and rogue values | `cs-c1-rogue-code` QK |
| Writing algorithms for unfamiliar problems | `cs-c1-digits-code` QK, `cs-c1-string-code` QK, `cs-c1-array-code` QK |
| Standard functions, modules and subprograms | `cs-c1-modules` Q, `cs-c1-plan-modular` Q |
| Logical operators in programs | `cs-c1-logic-code` QK |
| Traversals | `cs-c1-traversal` JQK, `cs-c1-traversal-use` JQ, `cs-c1-tree-code` QK |
| Compression, and comparing methods | `cs-c1-lossy` JQ, `cs-c1-ratio` QK, `cs-c1-rle` QK, `cs-c1-rle-code` QK |
| Test data | `cs-c1-test-data` JQ |
| Dry runs | `cs-c1-dry-run` K |
| Finding what an algorithm is for | `cs-c1-purpose` K |

### 4 Principles of programming

| Spec line | Cards |
|---|---|
| Types of language | `cs-c1-paradigms` JQ, `cs-c1-lang-types` JQ, `cs-c1-lang-fit` K, `cs-c1-procedural-pros` Q, `cs-c1-plan-paradigms` Q |
| Objects, classes and methods | `cs-c1-class-object` JQ, `cs-c1-inheritance` QK, `cs-c1-encapsulation` QK, `cs-c1-class-code` K, `cs-c1-oop-proscons` Q, `cs-c1-write-class` QK |
| Why languages are standardised | `cs-c1-lang-standards` QK |
| Ambiguity in natural language | `cs-c1-ambiguous-sentence` K, `cs-c1-unambiguous` JQ |
| Syntax diagrams and BNF | `cs-c1-bnf-allowed` Q, `cs-c1-bnf-write` JQK, `cs-c1-syntax-diagram` QK, `cs-c1-bnf-spot` K |
| High and low level languages | `cs-c1-high-low` JQ, `cs-c1-low-only` QK |

### 5 Systems analysis

| Spec line | Cards |
|---|---|
| Waterfall and Agile | `cs-c1-waterfall-agile` JQ, `cs-c1-waterfall-stages` JK, `cs-c1-which-approach` K |
| Feasibility, cost, time and budget | `cs-c1-feasibility` QK |
| Ways to investigate | `cs-c1-investigate-which` K, `cs-c1-investigate-proscons` Q |
| Abstraction and decomposition | `cs-c1-abstraction` Q, `cs-c1-decomposition` Q, `cs-c1-abstraction-or` J |
| Data flow diagrams | `cs-c1-dfd-symbols` J, `cs-c1-dfd-spot` K, `cs-c1-dfd-draw` QK |
| Choosing hardware and software | `cs-c1-choose-kit` JQK |
| Changeover | `cs-c1-changeover` JQ, `cs-c1-changeover-which` K |
| Alpha, beta and acceptance testing | `cs-c1-test-types` JQK |
| Maintenance | `cs-c1-maintenance` JQ |
| Backup and recovery | `cs-c1-backup-types` JQK, `cs-c1-recovery` JQ, `cs-c1-plan-backup` Q |
| Documentation | `cs-c1-docs-sort` J, `cs-c1-docs-maintenance` QK, `cs-c1-docs-user` Q |

### 6 System design

| Spec line | Cards |
|---|---|
| Current approaches to interface design | `cs-c1-hci-approaches` JQK, `cs-c1-nl-interface` Q |
| Natural language interfaces and spoken ambiguity | `cs-c1-nl-interface` Q, `cs-c1-spoken-ambiguous` QK |
| Design review | `cs-c1-design-review` Q |
| Judging a finished system | `cs-c1-judge-system` JQ |

### 7 Software engineering

| Spec line | Cards |
|---|---|
| Tools for analysis, specification, design and testing | `cs-c1-tools-stages` J, `cs-c1-case-tools` QK |
| IDEs and debugging tools | `cs-c1-ide` JQ, `cs-c1-debug-tools` JQK |
| Version management | `cs-c1-version-management` JQK |

### 8 Program construction

| Spec line | Cards |
|---|---|
| Compilers, interpreters and assemblers | `cs-c1-compiler-interpreter` JQ, `cs-c1-assembler` QK, `cs-c1-which-translator` K |
| Stages of compilation | `cs-c1-compile-order` J, `cs-c1-compile-stage` JQK, `cs-c1-tokens` JQ, `cs-c1-semantic` K, `cs-c1-optimisation` QK, `cs-c1-plan-compile` Q |
| Translation and execution errors | `cs-c1-error-when` J, `cs-c1-error-define` QK |

### 9 Economic, moral, legal, ethical and cultural issues

| Spec line | Cards |
|---|---|
| Social and economic effects | `cs-c1-effect-type` J, `cs-c1-plan-society` Q |
| Codes of conduct | `cs-c1-conduct` QK, `cs-c1-plan-conduct` Q |
| Effects on employment | `cs-c1-jobs-change` JQ, `cs-c1-plan-jobs` Q |
| Legislation | `cs-c1-law-which` J, `cs-c1-law-dpa` QK, `cs-c1-law-cma` JQK, `cs-c1-law-ipa` QK, `cs-c1-law-foi` QK, `cs-c1-plan-law` Q |
