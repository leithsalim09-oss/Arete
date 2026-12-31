/* Comp Sci is learnt from its cards (Leith, 27 Dec 2026: "remember cards is teacher of cs"), so new ones come in the order you would teach
   them: basics first, then what builds on them. Revise, Today and the Cards table all follow it (play-cards.js). How many a day is
   revise.js. Ids are without their "cs-". A card that is not listed comes after the listed ones in its topic.
   Check with node tools/checks/decks.cjs. More: docs/play-cards.md. */
window.A.cardOrder = {
  'c-hash-tables': [
    'hash-purpose hash-ascii good-hash hash-collision hash-search hash-bad hash-better mid-square last-digits c1-key-value',
    'c1-hash-update'
  ].join(' '),
  'c-computer-architecture': [
    'vn-diagram cu alu pc mar mdr cir accumulator status-register buses fetch fetch-trace store-cycle branch-cycle bottleneck harvard',
    'ram-rom volatile address-bits memory-levels cache cache-size clock-speed wider-word cores multicore-office parallel-lines parallel-rewrite',
    'cores-limit speedup amdahl-time speedup-discuss gpu render-why parallel-develop modern-cpu-plan',
    'asm-what asm-why asm-ldasta asm-dat asm-trace asm-write asm-branch asm-compare asm-if asm-countloop asm-rogueloop asm-sequence',
    'asm-validate asm-attempts asm-readings asm-mov asm-regtrace xor-trace asm-reg-count asm-reg-loop asm-change',
    'why-secondary hdd-ssd flash-card optical drive-choice storage-justify defrag qr qr-uses rfid touchscreen voice-kinds voice-command voice-proscons voice-suit device-pick',
    'output-pick'
  ].join(' '),
  'c-operating-systems': [
    'kernel-process kernel-memory kernel-device kernel-store plan-os modes modes-choose modes-describe stock-control multitasking multiprog-how embedded-os os-type',
    'interfaces interface-choice directories utilities utility-describe buffer double-buffer spooling open-source bespoke',
    'interrupt-why interrupt-types interrupt interrupt-priority interrupt-nested polling cpu-scheduling process-states name-state',
    'time-slice-poll round-robin sjf mlfq starve high-level-sched threading partition-need partitions mem-fragmentation paging-seg virtual-memory',
    'plan-partition',
    'control-loop robots automation plan-automated safety-critical safety-measures fail-safe expert-parts expert-use expert-limits expert-effects cad animation-uses supercomputer',
    'weather intranet search-engine email forum voip online-shop plan-internet plan-policy'
  ].join(' '),
  'c-databases-and-sql': [
    'redundancy consistency independence why-relational relational-vs-other primary-key foreign-key composite-key secondary-key',
    'ref-integrity many-to-many erd first-nf nf-rules 3nf normalise design-3nf valid-verif valid-choose',
    'query-language sql-select sql-quotes sql-order sql-two-cond sql-or sql-dates sql-read sql-join sql-which-field sql-sub sql-not-in',
    'sql-group sql-insert sql-update sql-delete sql-create sql-notnull sql-error',
    'data-to-info file-purpose records design-record why-fixed record-position file-orgs serial-seq seq-search master-trans',
    'master-update update-chart seq-update process-io index multi-index-why multi-index-trace index-add direct-file overflow-area',
    'reorganise',
    'dbms data-dictionary user-views lost-update double-booking gfs trans-log backup-archive distributed-what distributed-pros',
    'distributed-db big-data unstructured warehouse-mining predictive plan-bigdata'
  ].join(' '),
  'c-data-representation': [
    'bit-byte-word convert why-hex bin-add hex-add int-range sign-magnitude twos-how neg-16 sign-vs-twos twos-add twos-subtract overflow',
    'left-shift arith-right logical-arith bitmap-shift shift-code',
    'fixed-point fp-decode fp-decode-neg fp-encode fp-encode-neg is-normalised why-normalise fixed-float int-float float-tradeoff mantissa-exponent',
    'not-exact nearest-stored trunc-vs-round trunc-round underflow types-storage type-choice charset-what unicode text-storage'
  ].join(' '),
  'c-networks': [
    'serial-parallel duplex duplex-choose switching packet multiplexer mux-why tdm-fdm mux-drawback transfer real-rate cloud-upload provider-justify',
    'router-switch kit-roles csma ring wireless-kit wireless-protocol wireless-secure usb-bluetooth wireless-choice portable-uses',
    'lan-wan protocol-what standards tcpip-use tcp-ip-roles why-layers tcpip-layers handshake tcp-file tcp-udp ip-mac dhcp dns http-https ftp smtp-imap',
    'name-protocol page-journey routing-table link-costs cost-route route-factors backbone'
  ].join(' '),
  'c-cyber-security': [
    'data-dangers malicious attack-kinds malware-types malware-entry malware-protect phishing hats pen-test access-levels password-rules two-factor',
    'firewall write-protect update-check clerical byod-risks byod-measures plan-attacks plan-hotel',
    'crypto-why caesar cipher-code sym-asym sym-steps sym-why enc-proscons asym-steps digital-signature xor-encrypt mod-encrypt dh-process dh-calc',
    'cipher-strength password-hash biometrics biometric-steps biometric-compare biometric-problems biometric-objections backup-plan',
    'dr-options contingency'
  ].join(' '),
  'c-programming-fundamentals': [
    'c1-high-low c1-low-only c1-var-const c1-self-doc c1-improve-code c1-constructs c1-which-loop c1-loop-bug c1-divmod-what c1-divmod',
    'c1-digits-code c1-validate-code c1-rogue-code c1-string-code',
    'c1-ambiguous-sentence c1-unambiguous c1-lang-standards c1-syntax-diagram c1-bnf-allowed c1-bnf-spot c1-bnf-write c1-assembler',
    'c1-compiler-interpreter c1-which-translator c1-compile-order c1-tokens c1-semantic c1-optimisation c1-compile-stage',
    'c1-plan-compile'
  ].join(' '),
  'c-procedural-programming': 'c1-modules c1-scope-life c1-scope-trace c1-by-value c1-param-trace c1-function-code c1-plan-modular',
  'c-object-oriented-programming': [
    'c1-lang-types c1-lang-fit c1-class-object c1-class-code c1-encapsulation c1-inheritance c1-write-class c1-oop-proscons',
    'c1-paradigms c1-procedural-pros c1-plan-paradigms'
  ].join(' '),
  'c-recursion': 'c1-rec-needs c1-rec-trace c1-rec-code c1-rec-loop',
  'c-testing-and-debugging': 'c1-test-data c1-dry-run c1-purpose c1-error-define c1-error-when c1-debug-tools c1-ide c1-tools-stages c1-case-tools c1-test-types',
  'c-algorithms': 'c1-algorithm c1-flowchart c1-flow-to-code c1-lossy c1-ratio c1-rle c1-rle-code',
  'c-searching-algorithms': 'c1-code-linear c1-binary-trace c1-code-binary c1-linear-binary',
  'c-sorting-algorithms': [
    'c1-why-sorts c1-bubble-pass c1-code-bubble c1-insertion-pass c1-code-insertion c1-quick-split c1-code-quick c1-name-sort',
    'c1-sort-compare'
  ].join(' '),
  'c-graph-and-path-algorithms': 'c1-shortest',
  'c-complexity-and-big-o': 'c1-bigo-count c1-bigo-code c1-bigo-graph c1-bigo-double c1-bigo-table c1-bigo-memory',
  'c-data-structures': 'c1-array-why c1-array-read c1-array-bounds c1-array-code c1-array-record c1-record-code c1-pick-structure',
  'c-stacks-and-queues': 'c1-stack-trace c1-push-pop c1-stack-overflow c1-queue-trace c1-enqueue c1-stack-or-queue',
  'c-linked-lists': 'c1-ll-node c1-ll-insert c1-ll-delete c1-ll-array c1-ll-code',
  'c-trees': 'c1-tree-build c1-traversal c1-traversal-use c1-tree-array c1-tree-delete c1-tree-code',
  'c-software-development': [
    'c1-waterfall-stages c1-waterfall-agile c1-which-approach c1-feasibility c1-investigate-proscons c1-investigate-which',
    'c1-abstraction c1-decomposition c1-abstraction-or c1-dfd-symbols c1-dfd-spot c1-dfd-draw c1-design-review c1-choose-kit',
    'c1-hci-approaches c1-nl-interface c1-spoken-ambiguous',
    'c1-version-management c1-changeover c1-changeover-which c1-docs-user c1-docs-maintenance c1-docs-sort c1-judge-system',
    'c1-maintenance c1-backup-types c1-recovery c1-plan-backup'
  ].join(' '),
  'c-boolean-logic': [
    'c1-logic-code c1-name-gate c1-truth-table c1-expression-table c1-identities c1-de-morgan c1-which-law c1-bool-first c1-bool-spot',
    'c1-set-clear c1-mask c1-xor-key'
  ].join(' '),
  'c-legal-and-ethical-issues': [
    'c1-law-dpa c1-law-cma c1-law-ipa c1-law-foi c1-law-which c1-plan-law c1-conduct c1-plan-conduct c1-effect-type c1-jobs-change',
    'c1-plan-jobs c1-plan-society'
  ].join(' ')
};
