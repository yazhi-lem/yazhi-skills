# Code and image style profile — yazhi-api and yazhi-dev

Status: current · Owner: Vajra · Verified: 2026-12-01
Scope: The concrete style rules behind `code-designer` and `code-architect`. Read the owning repo's current docs before applying them; this page is a map, not a replacement.

## Sources of truth

| Repo | Read first | Style authority |
|---|---|---|
| `yazhi-api` (Python service) | `CONTEXT.md`, `docs/GUIDE.md`, `.yazhi/skills/sdlc/SKILL.md`, `pyproject.toml`, `docs/testing/STRATEGY.md` | Google Python Style Guide via the `styleguide` fork; `ruff` with a no-new-findings baseline |
| `yazhi-dev` (Next.js site) | `CONTRIBUTING.md`, `docs/SITE.md`, `src/README.md`, `brand-kit/`, `tsconfig.json`, `eslint.config.mjs` | Strict TypeScript, Next.js App Router, Tailwind tokens, brand kit v1.1 |

## Readability rules

### Python service

- **Google style, 100-character lines.** Full type annotations and Google-style docstrings (`Args:`, `Returns:`, `Raises:`) on public functions.
- **Thin transport.** gRPC handlers and route handlers validate and delegate; orchestration lives in `core/pipeline.py` or `orchestrator/`; domain logic lives in `domains/`.
- **One owner per module.** A new retriever goes in `rag/`, a new agent in `agents/<id>/`, a new domain schema in `domains/<domain>/`. Do not put business logic in `services/` or `endpoints/`.
- **Tests are colocated `<module>_test.py`.** `test_*.py` is not collected. No `sleep`, no global-settings monkeypatch, no assertion-free test.
- **Log and trace, never print.** Use `core.logging.get(__name__)` and `core.observability.span()`; no token, prompt, or corpus text in attributes.
- **Data has one authority.** Postgres for typed rows and migrations; no second vector engine; no models or weights in the API repo.
- **Dependencies are a cost.** Prefer pure Python; add runtime dependencies to both `pyproject.toml` and `requirements.txt`.

### Next.js site

- **Strict TypeScript, no `any` at a boundary.** Put shared types in `src/lib/` or a package; route handlers stay thin and call the typed API kernel.
- **One route, one seam.** Pages compose sections; shared UI lives in `components/ui` or `@yazhi/bubble`; shared workspace shells live in `@yazhi/workspace`. Do not copy a component to vary one prop.
- **Server/client boundary is explicit.** Keep secrets and upstream calls on the server; a client component receives typed props, not raw fetch credentials.
- **Use design tokens.** Colour, type, spacing, radius, and motion come from `src/styles/tokens.css`; no raw hex or pixel values in a component.
- **Tamil is native text.** Use the Tamil font stack and normal tracking. Never letter-space Tamil; it splits grapheme clusters.
- **Accessibility is a build gate.** Visible focus, contrast, semantic headings, alt text, reduced-motion handling, and a phone-width check.

## Scalability rules

| Decision | Default | Reject |
|---|---|---|
| Ownership | One repo/package owns a capability | Shared logic copied across a client and a handler |
| Contract | Versioned proto, OpenAPI, or TypeScript type; additive first | Breaking a consumer without a merge order |
| Data | One authoritative store; tenant and residency keys | Dual writes or a second store for convenience |
| Failure | Timeout, bounded retry, circuit breaker, graceful degradation | Silent fallback or `except: pass` |
| Observability | Span/metric/log on every new I/O path | Secrets, prompts, or high-cardinality attributes |
| Tests | Behaviour-level, contract fixtures, failure injection | Global patches, sleeps, mocks of private internals |
| Rollout | Compatible version, flag, tested rollback, staged proof | Big-bang merge with no rollback |

## Images and assets

| Asset | Default | Rules |
|---|---|---|
| Logo, mark, icon | SVG | Use `brand-kit/`; preserve bubble ratios and clear space; solid fill, no shadows or gradients |
| Screenshot | WebP or PNG | Capture the current app; set width and height; write alt text |
| Illustration | SVG or WebP | Record source and license; keep a responsive variant |
| Photography | WebP or AVIF | Compress, set dimensions, avoid layout shift, keep a fallback |
| Tamil text | Live text | Native font, normal tracking; image only when unavoidable |

- **Sharpness and scale.** Prefer vector for marks and line art; raster only for screenshots and photography. Generate `srcset`/sizes for content images.
- **Stable layout.** Every image declares width and height or an aspect ratio. No image may push content after load.
- **Dark and light.** Supply the correct mark variant for the surface; do not recolour a light-ground mark with CSS filters.
- **Alt text is part of the asset.** Decorative images use empty alt; informative images say what the reader needs, not the filename.
- **Do not bake Tamil into an image.** Live text remains selectable, searchable, and screen-readable.


## Internal companions

The shared skills stay portable. The repo-specific paths, commands, and invariants live in the consuming repo:

| Repo | Read |
|---|---|
| `yazhi-api` | `AGENTS.md`, `.yazhi/README.md`, `.yazhi/skills/api-components`, `.yazhi/skills/architecture`, `.yazhi/skills/design`, `.yazhi/skills/testing` |
| `yazhi-dev` | `AGENTS.md`, `docs/SITE.md`, `src/README.md`, `brand-kit/`, `packages/README.md` |

When a shared rule and a repo companion disagree, the repo's current `CONTEXT.md` / `docs/GUIDE.md` / `docs/SITE.md` wins for that repository.
## Review checklist

- [ ] The owning repo's `CONTEXT.md` / `docs/GUIDE.md` / `docs/SITE.md` was read before the design.
- [ ] One owner and one contract are named; no duplicated business logic.
- [ ] Types, schemas, or props exist at the boundary; no untyped dict or `any`.
- [ ] Loading, empty, error, and success states are designed.
- [ ] Tokens, fonts, contrast, focus, and reduced motion are checked.
- [ ] Tamil strings are native and unletter-spaced; a native reviewer is named.
- [ ] Images have format, dimensions, alt text, and dark/light pairing.
- [ ] Failure, observability, test proof, rollout, and rollback are named.
- [ ] The design note states the trade-off and what is out of scope.
