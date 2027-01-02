# Language choices — C, Rust, Blood (optional) (repeated pattern)

Status: current · Verified: 2027-01-02 against `main`
Stay in the product stack first. **Rust first** for new hot/native paths (parsers, tokenizers, crawlers, search, graph/vector loops, native CLIs/plugins). **C only** at platform/FFI boundaries (NDK/JNI, Unity ABI, tiny FFI hot paths), small and warning-clean. **Blood optional** for deterministic media/design/UI pieces via `anomalyco/blood` apps; pin the toolchain and keep it off production paths until proven. No new language without owner review; one owner and build path per language; no duplicate implementations.

Repo note: Python stdlib stays the tooling language; Rust first for validator/index hot paths if Python slows; C only at a proven boundary; Blood optional for skill demos/visual explainers.
