fix(skills): close the one-way brand-voice contract

brand-voice-reference.md and docs/choose-a-skill.md both promise that the
reference document is what tone-of-voice-application applies whenever it
runs, and the reference asks for `VOICE SOURCE: brand-voice-reference.md`
in the output. The skill never named the file, so its Step 1 only ever
searched the request or the repo at large and the brand-voice branch was
unreachable in practice: an agent with the reference sitting in the repo
still fell through to the default rules.

Step 1 now checks brand-voice-reference.md at the repo root first, states
that it overrides the Step 2 defaults, and reports the matching VOICE
SOURCE line. Adds the failure mode that caused this — defaulting because
the voice was not pasted into the prompt, when the repo already holds it.

Verification: validate_skills.py --strict, build_index.py --check and
build_skill_bundle.py --per-skill --check all pass at 144 skills in 19
categories with 0 errors and 0 warnings.
