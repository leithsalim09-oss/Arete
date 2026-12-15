# February Economics papers

Each entry in approved.js represents one reviewed 40-mark option. Keep draft JSON separate. The existing connector imports individual questions for practice and truncates source references. The simulator uses the reviewed source export to keep the complete stimuli and schemes.

Run `node tools/checks/econ.cjs docs/econ-mock-sample.json` to check a draft. Passing checks structure only. Review calculations, data, level descriptors, sources and wording before adding entries to the approved array. Use a stable unique id, a descriptive subtopic and the existing exam format. Use the detail strings "Mock Section A context (micro)" or "Mock Section B essay pair (macro)" with the appropriate side. Leave context and essay numbers out of new stems because the order varies. Each part may provide its own rating and topic. Otherwise it inherits the option defaults. Bump the service worker version when publishing.

Section A needs two same-side options. Section B needs three. A full paper combines opposite sides. The 75 and 150 minute timers already include extra time. The full rehearsal is optional and separate from scheduled sprints.

After finishing, send handwritten pages to a tutor with the marking note ID. The note includes the return format. The tutor saves feedback in Brain with a single JSON line containing the attempt ID and ordered integer marks. After sync the student applies the result once from Economics Race Sim. No self-marking is required.
