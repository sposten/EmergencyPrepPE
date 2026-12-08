# EmergencyPrepPE — The "Pro Enough" Guide to Emergency Preparedness

A calm, practical, budget-aware guide to planning for when things go sideways, without going full prepper: know your real risks, write a one-page household plan, keep a few boring supplies, stay safe through outages, fires, cold, heat and floods, and look out for your neighbors.

## Files in This Repository

- **[`pro-enough-emergency-preparedness-guide.md`](pro-enough-emergency-preparedness-guide.md)** — Full Markdown source (8 SVG figures, 7 Mermaid diagrams, checklists and hands-on exercises).
- **[`pro-enough-emergency-preparedness-guide.html`](pro-enough-emergency-preparedness-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-emergency-preparedness-guide.pdf`](pro-enough-emergency-preparedness-guide.pdf)** — Ready-to-share Letter PDF edition.
- **[`figures/`](figures/)** — SVG figures plus [`figures/make_figures.py`](figures/make_figures.py) to regenerate them.

## What's Inside

1. **Part 1: What We're Actually Preparing For** — Prepared vs. prepper (and the 90-second history from civil defense to FEMA, CERT and Ready.gov), the common disasters and the five problems they share, hazard maps for where you live (National Risk Index, flood maps, HeatRisk), watches vs. warnings and alerts (WEA, NOAA Weather Radio with SAME, local sign-ups), and a plans-first, budget-aware approach.
2. **Part 2: The Household Plan** — The one-page plan, communication (out-of-area contact, text first, meeting places, satellite/FRS/GMRS/ham pointers), stay or go, evacuation routes and people without cars, kids/elders/disabilities/medications/power-dependent devices/pets, and renters, apartments, dorms and roommates.
3. **Part 3: Supplies Without the Gear Worship** — Four kit tiers (EDC, car/work, go-bag, two-week home supply), water storage and treatment (boil and bleach numbers, the water heater reserve), rotating no-cook food, light/power/phones (flashlights not candles, power-bank math), sanitation and first aid, documents/cash/insurance basics and a home inventory, and digital preparedness.
4. **Part 4: Staying Safe at Home** — Smoke alarms, escape plans and extinguishers; carbon monoxide and generator safety; power outages and fridge/freezer food-safety timelines; cold (warm room, hypothermia/frostbite signs, frozen pipes); heat; and quick versions for floods, wildfire smoke, earthquakes and tornadoes.
5. **Part 5: The Ice Storm on Linden Street** — A running scenario: three roommates build their plan over a month on \$150, then ride out a multi-day outage after an ice storm (downed line, warm room, a CO alarm at 1:20 a.m., knowing when to leave), the recovery week (burst pipe, claims, scams) and an after-action review.
6. **Part 6: Community, Recovery, and When the Plan Meets Reality** — Neighbors, CERT and volunteering; claims, cleanup, mold and scams; mental health (Disaster Distress Helpline, 988); and a troubleshooting table for when plans break.
7. **Appendix A:** The "Pro Enough" Emergency Preparedness Cheat Sheet (numbers, life-safety rules, kit tiers, water and food numbers, twice-a-year check).
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (official guidance, hands-on training and organizations, books, apps, sibling guides).

## Build

```bash
uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-emergency-preparedness-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome, especially fact checks against current official guidance. [Open an issue](../../issues/new/choose) or send a pull request that edits `pro-enough-emergency-preparedness-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.

This guide is general information, not a substitute for training, professional advice, or instructions from emergency officials. In an emergency, call 911.
