"""Three Stamped Days: The Build Log Judge.

Prints the entry and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = """THE BUILD — three stamped days, one small company.
Company: Kestrel Pump Co. — seal kits that stop hand pumps and rain-barrel taps leaking, $14 a kit, sizes on the lid.
DAY 1 — stamp 17: I opened the company, took on my first AI hire, Wren. First job, exact: "List the 3 seal sizes for a 40mm bore pump: diameter, thickness, material; flag any you cannot source under $2."
DAY 2 — stamp 18: Wren's table came back neat, and wrong: a 38mm seal for a 40mm bore. My honest answer: the fault is mine — my notes said "standard bore"; I never gave her the bore table. Correction: 40.5mm, 4mm, EPDM; recheck all 3 rows against the bore, not the catalogue. Then I offered her the place, permanent, and set job two: "Write the lid label — which seal fits which pump, readable at arm's length with wet hands."
DAY 3 — stamp 19: label done, big type, bore first. First product on sale: Kestrel seal kit, $14, 3 EPDM seals, lid chart, spare washer.
Three stamps, one hire kept, one leak stopped.
17 — KESTREL-3"""


def main():
    entry = ENTRY.strip()
    if not entry or len(entry) > 1000:
        print("warning: entry length unexpected:", len(entry))
    print(entry)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception as exc:
        print("entry printed above; file write skipped:", exc)


if __name__ == "__main__":
    main()
