# CBDCs and Financial Control
*Central bank digital currencies: what they actually are, why 130+ countries are building them, and the surveillance trade-off underneath the sanctions-evasion story.*

---

## What Is It

A CBDC (central bank digital currency) is digital money issued directly by a central bank — not a bank deposit, not a stablecoin issued by a private company, but a direct liability of the central bank itself, the same legal status as physical cash. [geopolitics/dollar-weaponization.md](dollar-weaponization.md) already covers the headline reason CBDCs matter geopolitically: they're one of the tools enabling bilateral trade settlement that routes around SWIFT and dollar dependence. This file goes deeper on the mechanism itself — what a CBDC actually does differently from the digital money you already use, and the financial-control trade-off that comes bundled with the sanctions-evasion benefit.

According to the Atlantic Council's CBDC tracker, over 130 countries — representing 98% of global GDP — are exploring, piloting, or have launched a CBDC. That's a near-universal policy interest, but "exploring" and "launched at scale" are very different stages, and most of the 130 are still in the first category.

## Why It Matters

This connects directly to the dollar-erosion and de-dollarization trend already covered in [geopolitics/dollar-weaponization.md](dollar-weaponization.md), but it's worth its own file because the CBDC layer introduces a second axis that pure currency-reserve analysis misses: programmability. A CBDC isn't just digital money that bypasses Western payment rails — it's money a government can, by design, restrict, track, or expire. For personal financial preparation, that's a different risk category than "which currency should my savings be in" — it's a question about what financial privacy and asset control look like as more of the world's money supply becomes natively programmable.

## Core Concepts

### Retail vs. wholesale CBDCs

**Retail CBDC**: issued directly to individuals and businesses, functioning like digital cash for everyday transactions. China's e-CNY (digital yuan) is the largest live retail CBDC experiment — piloted since 2020 across dozens of cities, used for salary payments, transit, and retail purchases, with hundreds of millions of wallets opened (though actual regular usage remains a fraction of that).

**Wholesale CBDC**: restricted to banks and financial institutions for interbank settlement — the layer most relevant to the sanctions-evasion story, because it's what would let central banks settle cross-border trade directly, bank-to-bank, without routing through correspondent banks in New York or London. Project mBridge (a joint effort by China, Hong Kong, Thailand, the UAE, and the BIS) is the most advanced live wholesale CBDC bridge, explicitly designed to settle cross-border trade in participants' own currencies.

### China's e-CNY: the surveillance template

The digital yuan is built with what the People's Bank of China calls "controllable anonymity" — small transactions are relatively private, but the central bank retains full visibility and can trace any transaction if it chooses to. This is a fundamentally different privacy model than cash, which is genuinely anonymous, or even most bank transactions, which require a court order or regulatory process to trace at that level of granular, real-time detail.

The e-CNY has also been piloted with expiring balances — subsidies or stimulus payments programmed to be spent by a certain date or lose validity — and with spending restrictions tied to category (a subsidy that can only buy groceries, for instance). This is the practical meaning of "programmable money": the issuer can attach conditions to how, when, and on what the money can be spent, enforced automatically rather than through after-the-fact policy.

### The sanctions-evasion case

For a country like Russia or Iran under Western sanctions, a wholesale CBDC bridge is attractive precisely because it doesn't touch the dollar-based correspondent banking system that [dollar-weaponization.md](dollar-weaponization.md) describes as the mechanism of financial weaponization. If China and Russia can settle oil trade directly through a CBDC bridge, denominated in yuan or rubles, no US bank ever touches the transaction — and no US sanction can freeze it. This is still early-stage: transaction volumes on mBridge and similar pilots are a rounding error next to SWIFT's daily volume. But the infrastructure is being built now, for exactly this purpose, by exactly the countries with the strongest incentive to need it.

### The US position: opposition, not absence

The US Federal Reserve has studied a retail digital dollar (Project Hamilton, with MIT) but has not launched one, and there's active political opposition to a retail US CBDC specifically on financial-privacy and government-overreach grounds — a rare case where privacy advocates and financial-industry incumbents (who'd be disintermediated by direct central-bank accounts) are aligned against it. The practical effect: the US is not building the retail surveillance-capable digital currency China is, which matters for the comparison but also means the US isn't building the wholesale settlement infrastructure that would extend dollar-based cross-border efficiency either. Private-sector dollar stablecoins (Tether, USDC) are functionally filling some of that gap instead, backed by dollars but issued by companies, not the Fed.

## Key Considerations

**Programmability is the actual novelty, not the digital format.** Most money is already digital — a bank balance is a database entry, not physical currency. What's new with a CBDC is that the issuer can embed rules directly into the money itself, enforced without a separate compliance process. That's a meaningfully different tool than anything in the current financial system, for good (targeted stimulus, fraud reduction) and concerning (financial control) uses alike.

**Adoption is running far behind ambition.** China's e-CNY, despite years of pilots and hundreds of millions of opened wallets, still represents a small fraction of Chinese digital payment volume — Alipay and WeChat Pay dominate. The gap between "130 countries exploring" and "CBDCs meaningfully used at scale" is large and worth discounting headline numbers against.

**This reinforces, but doesn't replace, the currency-reserve story.** A CBDC bridge changes the plumbing of cross-border settlement; it doesn't by itself make the yuan or ruble a reserve currency, which [reserve-currency-history.md](reserve-currency-history.md) covers requires deep, liquid, trusted capital markets that China's capital controls still prevent.

## Getting Started

1. Read [geopolitics/dollar-weaponization.md](dollar-weaponization.md) first if you haven't — this file assumes that context and goes deeper on the CBDC mechanism specifically.
2. Track the Atlantic Council's CBDC tracker (atlanticcouncil.org/cbdctracker) for the actual status of any given country's program — the difference between "exploring" and "launched" matters enormously and headlines rarely distinguish.
3. Follow BIS (Bank for International Settlements) publications on Project mBridge for the most technically grounded reporting on cross-border CBDC settlement, since the BIS is a direct participant, not a commentator.

## Common Mistakes

**Treating "130 countries are developing CBDCs" as evidence of imminent transformation.** Most are in research or pilot phases with no launch timeline. The US dollar-based system isn't being displaced on any near-term horizon by this alone.

**Conflating CBDCs with cryptocurrency.** A CBDC is a centralized, government-issued liability with full issuer visibility and control — the opposite design philosophy from decentralized cryptocurrencies like Bitcoin. Lumping them together as "digital money" obscures the actual policy stakes.

**Missing the domestic financial-control angle by focusing only on the geopolitical one.** The sanctions-evasion story is real, but the programmable-money surveillance capability a CBDC enables applies just as much to a government's own citizens as to international rivals — it's worth weighing both.

## Resources

- **Atlantic Council CBDC Tracker** (atlanticcouncil.org/cbdctracker) — the most comprehensive, regularly updated status tracker across all 130+ countries; the best single source for cutting through hype.
- **BIS Project mBridge reports** (bis.org) — primary-source technical detail on the most advanced live cross-border CBDC settlement pilot.
- **"The digital yuan and China's monetary policy" — Peterson Institute for International Economics** — a rigorous, non-alarmist technical treatment of e-CNY's actual design and adoption data.

## Connections

- [geopolitics/dollar-weaponization.md](dollar-weaponization.md) — the parent context: SWIFT, sanctions, and de-dollarization; this file is the deep-dive on the CBDC mechanism that file references at overview depth.
- [geopolitics/reserve-currency-history.md](reserve-currency-history.md) — why deep capital markets and convertibility, not payment infrastructure alone, determine reserve currency status.
- [geopolitics/china-rise.md](china-rise.md) — CIPS and China's broader alternative financial infrastructure ambitions, of which e-CNY and mBridge are one piece.
- [finance/tax-optimization.md](../finance/tax-optimization.md) and [finance/investing-beyond-index-funds.md](../finance/investing-beyond-index-funds.md) — the personal-finance side of thinking about financial privacy and asset diversification as this infrastructure develops.

## Status
- [ ] Initial file written
- [ ] Could explain this to someone else
- [ ] Actively practicing or applying
- [ ] Connected to other knowledge files

*Last updated: 2026-07-22*
