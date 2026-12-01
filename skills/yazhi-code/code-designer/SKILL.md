---
name: code-designer
description: Use when designing or reviewing code and visual assets for readability and scale in a Python service or a Next.js site — naming, module and component boundaries, type contracts, design tokens, and image assets. Helps you follow the consuming repository's style profile instead of inventing a second one; architecture belongs to `code-architect`.
---

Readability is how the next person changes the code without a rewrite. This skill owns the concrete design language for code and images in a Python service and a Next.js site, using the consuming repo's style profile before proposing names, boundaries, tokens, or assets. `code-architect` owns architecture; `yazhi-code-design` owns the change plan.

## Design surfaces

| Surface | Readable default | Scale test |
|---|---|---|
| Module or route | One responsibility; path names the owner | A new reader can predict where a change goes |
| Function or component | One job; typed I/O; no hidden global state | It can be reused without copying its caller |
| Naming | Domain noun first; no decoder-ring abbreviations | The name survives a rename of the implementation |
| Data shape | Schema at the boundary; no untyped dict/`any` | A consumer can validate without reading the producer |
| State | Local first; shared only when two surfaces need it | Server state has one owner and one cache policy |
| Visual layer | Existing tokens, type, spacing, contrast, focus | A new screen needs tokens, not new CSS values |
| Image asset | Correct format, dimensions, alt text, responsive source | It survives dark/light, mobile, and slow networks |

## Workflow

1. **Read the style profile first.** For a Python service, read `CONTEXT.md`, `docs/GUIDE.md`, and the repo's lint/test config. For a Next.js site, read `docs/SITE.md`, `src/styles/tokens.css`, `brand-kit/`, and the TypeScript config. Do not invent a second style.
2. **Name the reader and the change.** Write one sentence: who reads this code or uses this screen, and what will they change next? If the answer is "everyone", the boundary is too broad.
3. **Define the contract before the body.** Put types/schemas/props at the boundary; keep handlers thin; move logic to the owning layer.
4. **Choose the smallest composable unit.** Prefer an existing package, registry, or component. Two real call sites before a shared helper; one stays inline.
5. **Design the state and data flow.** Name the source of truth, server/client split, and loading/empty/error/success states. Do not duplicate server state in a client store.
6. **Design the visual layer.** Use tokens for colour, type, spacing, radius, motion. Check contrast and focus. Tamil needs a native font and normal tracking — never letter-space.
7. **Design the asset.** Use SVG for marks/icons, WebP/PNG for screenshots, live text for Tamil. Define dimensions, responsive variants, alt text, dark/light pairing.
8. **Write a six-line design note and stop.** Outcome, boundary, contract, proof, assets, non-goals. Hand implementation to `yazhi-code-implement`; if the boundary crosses a service or package, hand to `code-architect`.

## Images and assets

| Asset | Default format | Rules |
|---|---|---|
| Logo, mark, icon | SVG | Use brand kit; preserve ratios/clear space; no shadows/gradients |
| Screenshot | WebP or PNG | Capture the current app; set dimensions; write alt text |
| Illustration | SVG or WebP | Record source/license; keep a responsive variant |
| Tamil text | Live text | Native font, normal tracking; image only when unavoidable |
| Photography | WebP/AVIF | Compress, set dimensions, avoid layout shift, keep fallback |

## Anti-patterns

- **Raw hex, pixel, or radius values in a component.** They bypass tokens and make the next theme change a hunt.
- **`any` or an untyped dict at a boundary.** The consumer cannot validate the shape and the error moves to runtime.
- **Business logic in a route or gRPC handler.** It makes the transport untestable and the logic unreachable from other surfaces.
- **Letter-spacing Tamil text.** Tracking splits grapheme clusters and breaks the script; use the Tamil font and line-height instead.
- **An image without dimensions or alt text.** It causes layout shift and excludes screen-reader users.
- **Designing architecture inside a component or helper.** If the change crosses a service, package, or data owner, use `code-architect`.

For the consolidated style profile see `docs/yazhi-code-style.md`; for the change plan see `yazhi-code-design`; for generic visual hierarchy see `visual-design`; for API shape see `api-design`; for code craft see `yazhi-code-standards`; for Tamil layout see `tamil-localization`.
