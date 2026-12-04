# Preserved external comparison scope

This is a public factual summary of the accepted A1–B comparison, not a new run. Source report SHA-256: `66b8fc7c227c56d5b92e69e420b108688a8a83def75b9ba4c98adf137903f51e`. Accepted validation archive SHA-256: `924cb824ae0b35cebe96177fe66ecc25786d7e471088a1ca917b86aa7c075923`. Original harness, failed attempts and logs remain in that privately preserved archive; no private file is needed for the checkpoint reproduction route.

The tested package was mmgroup 1.0.8, CPython 3.11 Windows AMD64; upstream tag v1.0.8 resolved to `8bcd8dbca562ee8b220bb0e354f34a02a7861294`. The disposable installation left the production environment unchanged. The recommended non-slow upstream suite passed 231 tests, deselected 27, and emitted two warnings (exit 0; 46.801 seconds). Slow tests were not run. All 292 hash-bearing installed RECORD entries were checked; no retained-wheel byte comparison was claimed.

| Comparison | Retained scope and result |
|---|---|
| Golay weights | All 4,096 words: 1,759,2576,759,1 at weights 0,8,12,16,24. |
| Parker squares | All 4,096 unsigned words obey the weight/4 sign law. |
| Commutators | 49,152 word-versus-basis weight-intersection checks. |
| Associators | 1,728 basis triples; not all word triples. |
| Leech short classes | All 98,280 distinct short-index labels and inverse index round trips. |
| Involution characters | Two standard order-two elements have degree-196883 characters 275 and 4371; no particular project phase word identified. |
| Triality | Order three and 27 selected modular cube-action checks (nine basis vectors at moduli 3,7,15). |
| Short-line transport | Six selected lines: type preservation and inverse round trips. |

Two failed attempts remain part of the evidence. The first used an integer PLoop constructor and hit `NameError: mat24` before lazy initialization; using `PLoop(GCode(0))` initialized the dependencies. The second harness used unsupported `x**g`; the final harness used documented `x*g`. This second error was in the audit harness, not a mathematical discrepancy in the library.

`XLeech2.gen_type(2)` yielded 98,260 items in the tested version: a final endpoint 98,560 omitted the final 20 expected labels up to 98,580. The library was not modified. Enumerating the documented short-index constructor over 0 through 98,279 supplied all 98,280 classes.

No verified coordinate/sign/scale adapter was completed for CP11's specified conjugator, the nearest lifts or CP17's 35 generators. Thus there was no coefficient-by-coefficient external verification of those actions. Modular spot checks and invariant agreement are weaker than rational full-basis equivalence. Both implementations also inherit Seysen's classical mathematics. GPT accepted this explicitly bounded fallback for manuscript preparation.

The original installation encountered TLS trust-store failures, then succeeded with an explicitly trusted host CA bundle while retaining certificate verification. No host certificate, dependency wheel or virtual environment is included here. Installed METADATA said BSD-2-Clause while registry/README prose said MIT; the tested source/distribution did not resolve the discrepancy. No mmgroup source or wheel is redistributed. This public summary records the discrepancy without selecting a licence for that third-party package.
