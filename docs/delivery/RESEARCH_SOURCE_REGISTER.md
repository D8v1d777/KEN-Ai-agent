# KEN — Delivery Research and Standards Register

**Accessed/rechecked:** 2027-01-02  
**Purpose:** Primary and research references for the delivery roadmap. Each reference is mapped to the claims it can support; it does not prove KEN implementation.

## A. KEN project source-of-truth documents

| ID | Source | Supports | Does not prove |
|---|---|---|---|
| KEN-01 | `AGENTS.md` | KEN identity, observation/evidence contract, no evidence laundering, authorization, least privilege, simulation separation and safety invariants | That any runtime module currently implements the contract |
| KEN-02 | `docs/ARCHITECTURE_DIRECTION.md` | Target architecture: causal knowledge model, inspectable rules, risk-aware planner, adapters, verification and resource philosophy | That the architecture exists in the code |
| KEN-03 | `docs/EVIDENCE_AND_VERIFICATION_STANDARD.md` | Evidence classes, typed probe contract, state machines, source provenance, exact-action approval and release gates | Actual behavior without direct tests |
| KEN-04 | `docs/REMEDIATION_ROADMAP.md` | Historical P0/P1/P2 gap categories, release checklist and engineering order | Current status of any listed task |
| KEN-05 | `benchmarks/REAL_WORLD_CHALLENGE_SUITE.md` | Open challenge catalogue and expected diagnostic domains | A hidden gold standard or independently adjudicated accuracy |

## B. Decision theory, information theory and statistical validation

| ID | Reference | Useful result / application | Boundary |
|---|---|---|---|
| SCI-01 | Shannon, C. E. (1948), “A Mathematical Theory of Communication”, Bell System Technical Journal 27, 379–423 and 623–656. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x | Entropy/information foundations used for uncertainty and expected information gain | Entropy is not correctness or intelligence |
| SCI-02 | Kaelbling, Littman & Cassandra (1998), “Planning and acting in partially observable stochastic domains”, Artificial Intelligence 101(1–2), 99–134. https://doi.org/10.1016/S0004-3702(98)00023-X | Belief-state planning under partial observability; informs explicit uncertainty and action selection | Exact POMDP solving can be computationally difficult; KEN needs bounded approximations |
| SCI-03 | Settles, B. (2009), “Active Learning Literature Survey”, University of Wisconsin–Madison TR1648. https://minds.wisconsin.edu/handle/1793/60660 | Query selection/active-learning methods and their empirical/theoretical trade-offs | KEN is not automatically a machine-learning model because it selects questions |
| SCI-04 | “Modern Bayesian Experimental Design” (Oxford repository). https://ora.ox.ac.uk/objects/uuid:83680674-e825-4818-9375-77246727482a/files/s6395w878b | Expected information gain as prior-to-posterior entropy reduction | EIG needs a defensible predictive distribution and does not itself account for risk/cost |
| SCI-05 | Murphy & Winkler (2007), “Scoring Probabilistic Forecasts: The Importance of Being Proper”, Weather and Forecasting 22(2). https://journals.ametsoc.org/view/journals/wefo/22/2/waf966_1.xml | Proper scoring rules for honest probability evaluation | A score cannot repair poor labels or a biased test split |
| SCI-06 | NIST/SEMATECH Engineering Statistics Handbook, confidence intervals for proportions. https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm | Wilson score interval and small-sample proportion uncertainty | The interval still depends on an appropriate sampling design |

### Core formulas in this pack

Entropy:
\[
H(b)=-\sum_i b_i\log_2 b_i
\]

Expected information gain:
\[
EIG(t)=H(b)-\sum_o P(o\mid t,E)H(b_{t,o})
\]

Brier score for binary calibration:
\[
BS=N^{-1}\sum_i(p_i-y_i)^2
\]

Wilson interval:
\[
\frac{\hat p+\frac{z^2}{2n}\pm z\sqrt{\frac{\hat p(1-\hat p)}n+\frac{z^2}{4n^2}}}{1+\frac{z^2}n}
\]

See `THINKING_MODE_MATHEMATICAL_SPEC.md` for assumptions, decision costs, correlation handling and RSI paired comparisons.

## C. Device cybersecurity and interoperability

| ID | Source | Supports | Boundary |
|---|---|---|---|
| STD-01 | NISTIR 8259A, IoT Device Cybersecurity Capability Core Baseline (2020). https://doi.org/10.6028/NIST.IR.8259A | Seven baseline device capabilities: identification, configuration, data protection, logical interface access, software update, cybersecurity state awareness and device security | NIST's 2020 capability baseline remains a separate final document; it is not the 2020 NISTIR 8259 manufacturer-activities report that was withdrawn in 2026. It is guidance, not implementation proof. |
| STD-02 | NIST Technical Device Cybersecurity Capabilities Catalog. https://pages.nist.gov/IoT-Device-Cybersecurity-Requirement-Catalogs/technical/ | More detailed capability requirements aligned with NISTIR 8259A | Apply to the product's actual scope and risk context; do not treat catalog coverage as a product certification. |
| STD-03 | NIST SP 800-213, IoT Device Cybersecurity Guidance. https://csrc.nist.gov/pubs/sp/800/213/final | Requirements and risk framing for integrating IoT products | Federal guidance context; adapt proportionately. Recheck current revision/status before implementation. |
| STD-04 | Bluetooth Core Specification 7.0, Part A, Security Overview. https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/Core_v7.0/out/en/architecture%2C-change-history%2C-and-conventions/architecture--arch-.html | Pairing, bonding, device authentication, encryption and message integrity as distinct security features | A generic BLE client is not compatible with every device-specific GATT service |
| STD-05 | Android Developers, Bluetooth permissions. https://developer.android.com/develop/connectivity/bluetooth/bt-permissions | Android 12+ scan/advertise/connect permissions and Companion Device Manager option | Android-specific, version-dependent implementation |
| STD-06 | Connectivity Standards Alliance, Matter 1.6 release announcement (2026-06-17). https://csa-iot.org/newsroom/matter-1-6-enables-more-intuitive-setup-multi-ecosystem-experiences-and-context-driven-control/ | Confirms Matter 1.6 release and announces NFC-based commissioning and other device-management updates | Announcement is not a substitute for the full version-matched Core, Application Clusters and Device Type Library specifications. Pin the exact specification/SDK/device versions used. |
| STD-07 | Connectivity Standards Alliance, Matter FAQ. https://csa-iot.org/all-solutions/matter/matter-faq/ | Matter's use of BLE for setup and Wi-Fi/Thread/Ethernet for connectivity | Does not make all Wi-Fi/BLE devices Matter compatible |
| STD-08 | IETF RFC 6762, Multicast DNS. https://datatracker.ietf.org/doc/rfc6762/ | Local-link DNS-like discovery | Discovery does not authorize access or prove service health |
| STD-09 | IETF RFC 6763, DNS-Based Service Discovery. https://datatracker.ietf.org/doc/rfc6763/ | Service-type-based discovery on a named local domain | Only advertised services are discoverable; do not infer hidden capabilities |
| STD-10 | NFC Forum, NDEF Technical Specification. https://nfc-forum.org/build/specifications/data-exchange-format-ndef-technical-specification/ | Standard message/record format for NFC application data | NDEF does not disclose arbitrary device internals or authorize commands |
| STD-11 | OWASP Internet of Things Top 10. https://owasp.github.io/www-project-internet-of-things/ | Weak credentials, insecure network services and ecosystem-interface risks | Awareness catalogue; pair with current vendor/security standards |
| STD-12 | NISTIR 8259 Rev. 1, Foundational Cybersecurity Activities for IoT Product Manufacturers (2026-04-20). https://doi.org/10.6028/NIST.IR.8259r1 | Current NIST manufacturer-activities guidance spanning pre-market and post-market IoT product lifecycle | Supersedes NISTIR 8259 (2020), not the separate NISTIR 8259A capability baseline. Recheck implementation applicability and any later revision. |

## D. Simulation and development environments

| ID | Source | Verified product statement | Use/qualification |
|---|---|---|---|
| SIM-01 | Wokwi FAQ. https://docs.wokwi.com/faq | Locates projects saved without sign-in using the same browser/device | This is not offline use or cross-device persistence. Verify the exact anonymous run/save workflow and selected board/peripheral model before relying on it. |
| SIM-02 | Microsoft MakeCode Online Accounts. https://makecode.microbit.org/identity/sign-in | Sign-in is not required to use MakeCode; sign-in adds cloud synchronization and persistent sharing links | Browser service availability is still required; export projects locally and hash them. |
| SIM-03 | Falstad CircuitJS. https://www.falstad.com/circuit/ | Direct interactive browser circuit simulator and sample circuits | Circuit-level only; not a universal firmware/radio simulator |
| SIM-04 | Renode project. https://github.com/renode/renode | Open-source virtual development framework for multi-node embedded systems; supports multiple CPU architectures and peripherals | Local installation and supported board models must be checked |
| SIM-05 | Electrubit Lab. https://lab.electrubit.com/ | Publisher advertises no-account online electronics/microcontroller simulation | UNQUALIFIED candidate. Do not make it a required dependency until current access, model fidelity, privacy, license and terms are independently checked. |
| SIM-06 | Mokxi. https://mokxi.com/ | Publisher advertises no-account online microcontroller/electronics simulation | UNQUALIFIED candidate. Do not make it a required dependency until current access, model fidelity, privacy, license and terms are independently checked. |

| SIM-07 | Wokwi Terms of Service. https://wokwi.com/legal/terms | The service is available to registered and non-registered users | Accountless availability does not imply offline operation, durable cross-device saving, unrestricted features or free use of every plan feature. |\n\n## E. Conversation design and accessibility

| ID | Source | Supports | Boundary |
|---|---|---|---|
| UX-01 | Google, “What is conversation design?” https://developers.google.com/assistant/conversation-design/what-is-conversation-design | Conversational interaction combines voice, visual, interaction, motion and UX writing disciplines | Use as a pattern reference, not a template to clone, current SDK guarantee or instruction to depend on Google Assistant runtime services. |
| UX-02 | Google, Visual Components Overview. https://developers.google.com/assistant/conversation-design/visual-components-overview | Visuals supplement prompts; cards, lists, carousels and tables have distinct use cases | Do not place irrelevant visuals on every turn |
| UX-03 | Google, Carousel. https://developers.google.com/assistant/conversation-design/carousel | Choice cards should have unique titles, consistent fields and accessible alt text; selection should be optional | Carousels are for image-differentiated options, not default navigation |
| UX-04 | Google, Suggestions. https://developers.google.com/assistant/conversation-design/suggestions | Suggestion chips can guide screen-based turns; voice-only interactions need spoken choices | Suggestions must remain optional |
| UX-05 | Google Assistant Snapshot (2020). https://blog.google/products-and-platforms/products/assistant/get-snapshot-your-day-google-assistant/ | Summary cards for important tasks and helpful recommendations | Historical product example; adapt the pattern, not proprietary assets |
| UX-06 | W3C WCAG 2.2. https://www.w3.org/TR/WCAG22/ | Current W3C Recommendation baseline for contrast, keyboard, target size, focus and other accessibility criteria | Full conformance requires a complete audit of the actual UI and applicable conformance requirements. |


### Source-version corrections checked on 2027-01-02

- NIST IR 8259 Rev. 1 is the current manufacturer-activities publication (April 20, 2026) and supersedes NIST IR 8259 from 2020. NISTIR 8259A is a distinct core device capability baseline and remains listed as final.
- Matter 1.6 was announced by the Connectivity Standards Alliance on June 17, 2026. Its announcement notes NFC-based commissioning additions. Implementation must still use the exact full specifications and SDK matching the target product/device.
- Android Bluetooth permission requirements differ by target API level. The Android 12+ permission split applies to apps targeting API level 31 or higher; do not apply it blindly to every platform version.
- Wokwi's official terms allow registered and non-registered users; its FAQ specifies that unsigned-in projects are located using the same browser/device. MakeCode says sign-in is not required, while cloud sync and persistent share links are account features.

## F. Evidence policy

For every knowledge claim, keep the stable source ID, exact title, publisher, URL, publication/revision date, access date, exact inspected section, supported claim, applicability, limitations, review state and reviewer.

When a source page changes or a standard is updated, recheck it before implementation. Matter 1.6 was announced in June 2026; NISTIR 8259 Rev. 1 was published on April 20, 2026 and supersedes the earlier NISTIR 8259 manufacturer-activities report. NISTIR 8259A is a separate capability-baseline document and remains listed by NIST as final. Do not silently upgrade a protocol/standard version in implementation. Keep the exact version used in source claims, adapter manifests and test reports.

**No reference in this register is a completion certificate for KEN.**
