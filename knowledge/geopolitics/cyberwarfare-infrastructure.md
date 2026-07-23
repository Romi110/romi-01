# Cyberwarfare and Critical Infrastructure
*Why state-sponsored hacking has shifted from stealing secrets to pre-positioning inside power grids and water systems — and what that does to the logic of deterrence.*

---

## What Is It

For most of the internet age, state-sponsored cyber operations were primarily about espionage (stealing data, intellectual property, communications) or narrow sabotage (Stuxnet's destruction of Iranian centrifuges, covered in [geopolitics/intelligence-and-power.md](intelligence-and-power.md)). Since around 2023, a different and more alarming pattern has become public: state actors, most prominently a Chinese state-sponsored group the US government named "Volt Typhoon," have been found embedded inside US critical infrastructure — electrical grids, water treatment systems, ports, and telecommunications — not stealing anything, just present, with no clear espionage objective. Security researchers call this "pre-positioning": establishing persistent access now that could be activated to disrupt infrastructure later, most plausibly in the event of a conflict (a Taiwan contingency is the scenario most analysts point to).

## Why It Matters

This changes the practical meaning of "war" before any shots are fired. If Romi's energy independence work ([energy/diy-renewable-energy.md](../energy/diy-renewable-energy.md), [energy/grid-tie-solar-nj.md](../energy/grid-tie-solar-nj.md)) has ever felt like a hedge against a vague or distant risk, this is the concrete mechanism that makes it a specific one: critical infrastructure is now a declared, active target for pre-positioned disruption, not a hypothetical one. It's also a clean example of the Stoic dichotomy of control this wiki keeps returning to — the geopolitical decision to target infrastructure isn't yours to influence, but reducing your own dependence on any single point of grid failure very much is.

## Core Concepts

### Volt Typhoon and pre-positioning

Volt Typhoon is the name US cybersecurity agencies (CISA, NSA, FBI) gave to a Chinese state-linked group discovered in 2023 to have maintained persistent, hidden access inside US critical infrastructure networks for at least five years — power, water, transportation, and communications systems across multiple US states and Guam (a strategically significant detail, given Guam's role as a US military staging point for any Taiwan contingency). Unlike traditional espionage intrusions, investigators found no evidence of data exfiltration — the access itself, dormant and ready to be activated, appears to be the objective. This is sometimes called "living off the land": using legitimate system administration tools already present in a network rather than custom malware, making the intrusion far harder to detect through normal security monitoring.

### Why infrastructure, not just espionage

The strategic logic, as US officials have described it: infrastructure disruption is a way to affect the will and capacity of a population and its government to sustain a conflict, without a kinetic (physical, shooting) act of war. If a Taiwan conflict began, disrupting power or water in a handful of US cities creates chaos, diverts government attention and resources, and pressures political leadership — all without a single missile crossing a border. This is a lower-cost, more deniable, and more reversible form of coercion than any conventional military action, which is exactly what makes it attractive as a pre-conflict or gray-zone tool.

### How this changes deterrence logic

Traditional deterrence rests on clear attribution and proportionate response — if a country attacks you, you know who did it and can respond accordingly. Cyber pre-positioning breaks both assumptions. Attribution is genuinely difficult and often circumstantial (Volt Typhoon's Chinese state linkage is assessed with high confidence by US intelligence, but "living off the land" techniques are specifically designed to blur the line between an intrusion and ordinary network activity). And because the access is dormant until activated, there's no clear triggering event to respond to — you're left deciding how to respond to *capability* and *presence* rather than to an actual attack, which is a much harder political and legal threshold to justify action against. This ambiguity is the point: it lets a state maintain leverage without ever crossing a line clear enough to justify a conventional response.

### The gray zone, more broadly

Cyber pre-positioning is one instance of a broader pattern in modern great-power competition: "gray zone" actions, designed to sit below the threshold that would trigger a clear military or diplomatic response, while still degrading an adversary's position. Ambiguous naval harassment in the South China Sea (see [geopolitics/southeast-asia-battleground.md](southeast-asia-battleground.md)), economic coercion short of formal sanctions, and disinformation campaigns are all part of the same category — actions calibrated specifically to avoid giving the target a clean casus belli.

## Key Considerations

**This is defensive posturing more than an imminent attack signal.** The consensus among US security officials is that Volt Typhoon-style access is preparatory — a capability held in reserve for a future crisis, not an indication that disruption is imminent absent one. Treat it as a structural risk to price into infrastructure planning, not a near-term prediction.

**Attribution difficulty cuts both ways.** The same ambiguity that lets China maintain deniable access also means the US and its allies engage in comparable operations against Chinese, Russian, and Iranian infrastructure — this is a feature of the domain, not a one-sided vulnerability. Stuxnet (US/Israel against Iranian centrifuges, per [intelligence-and-power.md](intelligence-and-power.md)) established this precedent from the other direction over a decade earlier.

**Grid resilience is genuinely actionable at the household level**, unlike most geopolitical risk. Distributed solar and battery storage don't stop a grid attack, but they meaningfully reduce a household's exposure to any grid disruption regardless of cause — weather, aging infrastructure, or state-sponsored sabotage all produce the same practical outcome (no power), and the same preparation covers all three.

## Getting Started

1. Read the CISA/NSA/FBI joint advisory on Volt Typhoon (cisa.gov) for the primary-source technical detail behind the public reporting.
2. If you haven't already, size a basic solar-plus-battery setup for essential loads (refrigeration, communication, medical needs) — see [energy/sizing-a-solar-system.md](../energy/sizing-a-solar-system.md) — as the practical, controllable response to this category of risk.
3. Track CISA's published critical infrastructure sector risk assessments (updated periodically) for which sectors are currently assessed as most exposed.

## Common Mistakes

**Treating this as a Hollywood-style imminent grid-down scenario.** The realistic risk is limited, targeted disruption during a specific crisis window, not a nationwide blackout — [geopolitics/us-empire-decline-preparation.md](us-empire-decline-preparation.md)'s general caution against over-indexing on dramatic scenarios applies directly here.

**Assuming this is unique to China.** Pre-positioning and infrastructure targeting is a general great-power practice; Volt Typhoon is the best-documented public case because US agencies chose to disclose it, not because the technique is exclusively Chinese.

**Confusing this with ordinary cybercrime.** Ransomware attacks on hospitals or pipelines (like Colonial Pipeline in 2021) are typically criminal, financially motivated, and unaffiliated with state pre-positioning campaigns, even though both target infrastructure — the actors, objectives, and appropriate response differ.

## Resources

- **CISA/NSA/FBI Joint Cybersecurity Advisory on Volt Typhoon** (cisa.gov, 2024) — the primary US government technical disclosure, the best single source on what was actually found.
- **"Sandworm" by Andy Greenberg** — a deeply reported account of Russian state-sponsored infrastructure attacks (notably against Ukraine's power grid), the clearest real-world precedent for what activated infrastructure sabotage actually looks like.
- **Dragos, Inc. industrial cybersecurity threat reports** — a private-sector firm specializing in industrial control system security; their annual reports are more technically granular than most government releases.

## Connections

- [geopolitics/intelligence-and-power.md](intelligence-and-power.md) — the broader covert-action toolkit this file's infrastructure focus sits within; Stuxnet is the direct historical precedent for state-sponsored infrastructure sabotage.
- [geopolitics/taiwan-strait.md](taiwan-strait.md) — the Taiwan contingency is the scenario most analysts connect to Volt Typhoon's Guam and continental-US targeting.
- [geopolitics/southeast-asia-battleground.md](southeast-asia-battleground.md) — gray-zone tactics (ambiguous, below-threshold coercion) as a broader pattern across South China Sea disputes and cyber operations alike.
- [energy/diy-renewable-energy.md](../energy/diy-renewable-energy.md) and [energy/grid-tie-solar-nj.md](../energy/grid-tie-solar-nj.md) — the concrete, personal-level response to grid-disruption risk regardless of its cause.

## Status
- [ ] Initial file written
- [ ] Could explain this to someone else
- [ ] Actively practicing or applying
- [ ] Connected to other knowledge files

*Last updated: 2026-07-22*
