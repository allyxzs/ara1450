# ARA 1450 · Mercury and the Sun

[Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Catch the swift planet at its widest step away from the glare.

## What it does

Mercury never strays far from the Sun in our sky, so timing is everything. This local planner solves Mercury's eccentric orbit (Kepler's equation, standard approximate elements), reports elongation, phase, distances and angular size for any date, scans ahead for the next greatest elongation, and lists the rare solar transits.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (deterministic, offline)

```console
$ ./bin/ara1450 demo
ARA 1450 · Mercury and the Sun — 2026-12-18
  elongation: 8.37° (west) · phase: 97.4%
  Sun 0.4611 AU · Earth 1.4269 AU · disc 4.72 arcsec
  next greatest elongation: 27.41° · 2027-03-17 (west)
  next transit: 2032-11-13
```

## Run it

Zero dependencies, standard library only. The server binds to `127.0.0.1` only — nothing leaves your machine. The web UI is trilingual (EN default, PT, ES) with a saved language preference.

```bash
./bin/ara1450 demo                 # deterministic offline demo
./bin/ara1450 plan exemplo/plano.json
./bin/ara1450 grafico assets/grafico.svg
./bin/ara1450 serve                # http://127.0.0.1:14500
make check                        # tests + chart diff + demo + example
```

## Local API

- `GET /api/health` → `{"ok":true,"agente":"ara1450","porta":14500}`
- `GET /api/demo` → demo result as JSON
- `POST /api/plan` → JSON body like `exemplo/plano.json`, result as JSON

## Tests

`make check` runs the full suite (core math, trilingual UI key parity across EN/PT/ES, README links, server health), regenerates `assets/grafico.svg` and diffs it byte for byte.

## Privacy

Local-first by design: no accounts, no telemetry, no external requests, no CDN. Your inputs never leave this computer.

## Honest limits

Approximate elements, good to a degree or so — a planning aid, not an ephemeris. Never point optics at the Sun; Mercury near the Sun is dangerous to hunt.

## License

MIT © 2026 allyxzs. Part of the ARA family of local, private agents.
