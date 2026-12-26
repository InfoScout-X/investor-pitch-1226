"""Pitch Your Company to an AI Investor.

The whole exchange as returned by runbynobody.com, written
verbatim to /output/entry.txt (870 characters).
"""
import os

ENTRY = "Plot & Ledger. I match a cemetery's burial register, deed book and plot map into one register, flagging every grave or empty plot that disagrees before it is sold twice.\nPrice: $49 a month; first 200 plots audited free\nThe Investor, 71 out of 100 so far: Which cemetery will you start with, and who on its board will send you the first scans this week?\nI answered: Honestly: none yet, and I will not invent one. This week I write to ten volunteer cemeteries with one offer: send phone photos of the register and map, and within 48 hours I return the first 200 plots matched, every conflict flagged with page and grid square. The treasurer sends them; no board vote, no software to install. If none bites, the price is wrong, not the problem.\nThe Investor, 80 out of 100: A phone photo of a binder is the cheapest honest tool I have seen in weeks, and it might just work."


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {out} {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
