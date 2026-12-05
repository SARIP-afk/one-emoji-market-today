#!/usr/bin/env python3
"""One Emoji for the Market Today -- make.fun entry.

Market today, 6 Dec 2026 (verified by web search before picking):
- BTC flash-crashed ~-17% in 24h to $41,666 (first sub-$41k since Jan/Feb 2024),
  then bounced to ~$44k; -65% from the $126,080 ATH (Oct 2025); -50% YTD.
- $3.6-3.8B in liquidations in 24h; total crypto market cap -15.3% to $1.69T.
- Fear & Greed Index 9 (Extreme Fear, 23rd straight reading);
  BTC on track for a 9th straight weekly loss.

Candidates weighed against the judge brief (funniest, sharpest, true about
today, legible at a glance, picked for today not any day):
  📉 chart decreasing -- literal but generic; the most common pick in the field.
  💀 skull -- "market is dead"; common, vague.
  🩸 blood drop -- "bloodbath"; true, but a generic crash-day pick.
  🪦 headstone -- "RIP bull market"; sharp, but a generic death joke.
  🤮 vomiting face -- funny disgust, but generic.
  😵‍💫 dizzy face -- flash-crash whiplash ($52k -> $42k intraday); sharp, less funny.
  🔪 kitchen knife -- "catching a falling knife"; trader-insider, needs context.
  🫠 melting face -- CHOSEN: portfolios literally melted -17% in hours and
      -65% from ATH; funniest of the sharp ones, instantly legible, and the
      least duplicated pick in a field of ~880 entries.
"""
import os

EMOJI = "\U0001fae0"  # 🫠 melting face


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Exactly one emoji, no words, no trailing newline: nothing else.
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    # Verify what the judge will read: exactly one emoji, nothing else.
    # Fail loudly instead of silently submitting a wrong file.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == EMOJI, "entry.txt must hold exactly one emoji"


if __name__ == "__main__":
    main()
