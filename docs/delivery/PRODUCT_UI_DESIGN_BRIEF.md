# KEN — Product UI and Conversation Design Brief

**Direction:** Google Assistant-inspired multimodal conversation patterns, redesigned with a distinctive, colourful, doodly KEN identity.  
**Status:** Design specification; no UI implementation or visual test is implied.

## 1. Product experience

KEN should feel like a calm, capable technical guide—not a terminal log viewer and not a toy. The user starts with a plain-language complaint or chooses a device. KEN explains what it can actually inspect, asks a useful question or runs a safe read-only check, then shows the evidence and the next safe step.

The interface should combine:
- conversation as the primary interaction;
- visual cards for evidence, device context and recommended next checks;
- suggestion chips for clear next choices;
- compact technical detail that can be expanded;
- an obvious stop/pause control and clear consent before any action.

Google Assistant's official conversation-design material is the interaction reference: multimodal prompts, visual cards, lists, carousels and chips should complement the spoken/text conversation rather than appear on every turn. Use those interaction principles, not copied Google brand assets, icons, code or exact screen layouts.

## 2. Visual personality: “friendly engineering notebook”

- **Colour:** a richer but controlled palette: soft sky/cyan, lilac, warm peach, butter yellow, mint and one deep ink/navy neutral. Define design tokens and contrast-tested semantic pairs; colour is never the sole status signal.
- **Doodles:** simple hand-drawn line illustrations—circuit paths, tiny diagnostic magnifiers, friendly device outlines, cable loops, small “aha” stars and progress sketches. Doodles are decorative accents; never hide labels or touch targets inside them.
- **Cards:** rounded, paper-like surfaces with restrained depth, clear hierarchy and consistent internal spacing. Use category accents, not a stack of heavy shadows.
- **Typography:** readable sans-serif body; expressive headings sparingly. Long logs and technical values use a legible monospace treatment.
- **Motion:** short, optional state transitions (card reveal, progress drawing, gentle acknowledgement). Honor reduced-motion preference; no perpetual animation.
- **Brand tone:** clear, mildly playful microcopy; blunt about uncertainty and risk. No pretending, no “magic” claims and no infantilizing the user.

Do not reproduce proprietary Google Assistant screenshots or assets. The requested reference is its visual/conversation grammar: snapshot summary, clear action cards, differentiated options and multimodal prompts.

## 3. Key screens

### 3.1 Home / Snapshot

At-a-glance cards:
- “Your devices” — only devices the user added or authorized.
- “Recent checks” — date, target, status and whether it was live or simulated.
- “Open cases” — the user's active diagnostics and next step.
- “Quick start” — “Diagnose a device”, “Review a previous case”, “Run a simulation”.
- “Privacy mode” — local-only state and any optional network transfer state.

No fabricated “system health score”. Do not show green “all good” if checks were not run.

### 3.2 Conversation workspace

- User message and KEN response with timestamps.
- A compact “what I know” evidence card with status labels: Live observation, User reported, Source fact, Inference, Simulated, Unknown.
- Competing hypotheses list with evidence supporting/contradicting each.
- A “why this check?” line naming the discriminating question and expected outcome.
- A primary next-step card with required permission, user effort, risk and fallback.
- A concise “not inspected” section to make blind spots visible.

### 3.3 Device detail card

Show display name, user-supplied model, platform/version if known, connection state, supported capabilities, permission status and last observation time. Mask identifiers by default. “Forget device” removes only the local relationship and its retained data according to the data-retention policy.

### 3.4 Action preview

For any permitted mutation, show the exact target, parameters, side effects, reversibility, required privilege, backup/rollback and independent verifier. The approve control must be explicit and bound to the exact operation. Deny/cancel must be equally clear. No action is preselected.

### 3.5 Result / resolution

Display one of:
- Verified by independent check.
- User confirmed.
- Improved but not verified.
- Not verifiable.
- Failed.
- Inconclusive / escalated.

Never collapse these into one “Fixed” badge.

## 4. Interaction grammar

Use the Google Assistant pattern as a reference:
- A natural-language prompt with a short spoken/text answer.
- Cards only when they add information or support scanning.
- Suggestion chips for likely replies or next actions.
- A list for options differentiated by title.
- A carousel only when images materially help compare choices; it must not force a selection.
- A table for static comparative data.
- Voice and screen surfaces must remain coherent. The spoken answer carries the essential result; the visual layer provides detail.

No more than the few most useful choices should be shown at once. Every suggestion must be optional and there must be a “none / skip / stop” path.

## 5. Accessibility and trust

Target WCAG 2.2 AA for the web UI:
- text contrast at least 4.5:1 for normal text and 3:1 for large text;
- never use colour as the only cue;
- keyboard navigation, visible focus and semantic labels;
- proper alt text for meaningful images;
- responsive reflow and text zoom;
- screen-reader announcement of state updates without repeated noise;
- no auto-playing audio without independent controls;
- respect reduced motion;
- generous touch targets and spacing;
- error messages explain cause, consequence and safe next action.

Status should combine colour, icon and text. For example, amber + clock + “Waiting for permission”, not just amber.

## 6. “Addictive” versus productively engaging

Interpret “addictive” as memorable, delightful and easy to return to—not manipulative. Do not build streak pressure, guilt copy, variable-reward loops, forced notifications, endless scroll or artificial delays to increase session time. For a diagnostic product, the best outcome is often a short successful session followed by the user leaving.

Use healthy engagement:
- clear progress through a finite case;
- small, meaningful confirmations;
- optional learning tips explaining a discovered fault;
- saved case history under user control;
- a visible “done for now” state;
- notifications only when useful, opted in and rate-limited.

## 7. UI acceptance criteria

- A first-time user can start a diagnosis without knowing technical jargon.
- The UI distinguishes live/user-reported/source/inferred/simulated/unknown evidence in text and accessible semantics.
- No simulated result appears as a real device state.
- A user can decline, cancel, pause and stop any flow.
- The interface never implies a repair has run when it has only been recommended.
- Contrast, focus, keyboard, screen reader, zoom and reduced-motion checks pass.
- Small screen and desktop layouts preserve primary actions and evidence.
- No proprietary Google assets are copied.
- A blinded usability test records task completion, time, confusion points and unsafe misunderstandings.

## 8. Design source references

- Google conversation design: https://developers.google.com/assistant/conversation-design/what-is-conversation-design
- Google visual components overview: https://developers.google.com/assistant/conversation-design/visual-components-overview
- Google carousel guidance: https://developers.google.com/assistant/conversation-design/carousel
- Google suggestions/chips: https://developers.google.com/assistant/conversation-design/suggestions
- Google Snapshot product example: https://blog.google/products-and-platforms/products/assistant/get-snapshot-your-day-google-assistant/
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
