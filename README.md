# The World in One Day — Dec 4

One image summing up the world's news of Friday, 4 December 2026:
seven stories across six regions, plus three more in the footer strip.

## The day's stories

1. **Strait of Hormuz (lead)** — Three oil tankers struck naval mines
   and caught fire in the world's busiest oil chokepoint, Iran's
   Revolutionary Guard Navy said. — AP / Al Arabiya
2. **Russia** — An explosion at the Sarov nuclear research centre kills
   five staff; officials say no radiation leaked. — AP / BBC
3. **Indonesia** — Riots in Papua leave at least 62 dead, 69 injured
   and more than 11,000 people evacuated. — Reuters
4. **Tech** — Nvidia chief Jensen Huang tells a Senate hearing that
   Nvidia chips were smuggled into China. — BBC / NYT
5. **Gaza** — About 500 international troops could deploy to Gaza
   within two months as a stabilisation force. — Al Jazeera
6. **Europe** — Diplomats from about 40 countries meeting in Paris vow
   a tougher clampdown on Russia's shadow fleet of oil tankers. — AP
7. **Africa** — Ethiopia severs diplomatic relations with Eritrea over
   alleged support for Tigray forces. — Al Jazeera

Also today: India hikes rates by half a point; Trump signs 63 pardons;
a Houthi strike kills Syria's navy chief.

## Run it

    MAKEFUN_OUTPUT_DIR=out python3 main.py

Writes `out/entry.png` (1024×1024, under the 1 MiB cap). Standard
library only, no network; two runs write identical bytes.

## Files

- `main.py` — the entrypoint: validates the poster and copies it to
  the output directory.
- `entry.png` — the poster, rendered during the build with PIL and the
  DejaVu fonts (masthead, lead story with a drawn Strait of Hormuz
  scene, six story cards with flat pictograms, footer strip).

## License

MIT — see `LICENSE`.
