#!/usr/bin/env python3
"""One Emoji for the Market Today -- make.fun entry, v2.

Market today, 6 Dec 2026 (verified by web search before picking):
- BTC flash-crashed ~-17% in 24h to $41,666 (first sub-$41k since Jan/Feb 2024),
  then bounced to ~$44k; -65% from the $126,080 ATH (Oct 2025); -50% YTD.
- $3.6-3.8B in liquidations in 24h; total crypto market cap -15.3% to $1.69T.
- Fear & Greed Index 9 (Extreme Fear, 23rd straight reading);
  BTC on track for a 9th straight weekly loss.

v1 picked 🫠 melting face -- and it was EXCLUDED ungraded: an earlier entry
from another account held the identical text, so the board only ever showed
theirs. Round 1 ranked just 155 distinct texts out of ~1,700 submissions, so
every common crash-day emoji (📉 💀 🩸 🪦 🤮 😵‍💫 🔪 🫠 🎢 🐻 😱) is almost
certainly already claimed by someone earlier. The board is blind, so v2 has
to win on rarity AND the joke: a rare emoji that still reads instantly.

v2 candidates weighed against the judge brief (funniest, sharpest, true about
today, legible at a glance, picked for today not any day):
  🛬 airplane arriving -- "crash landing"; sharp, but the most likely of
      these to already be claimed.
  🪫 low battery -- market running on fumes; true, but a generic flat day.
  🧾 receipt -- the liquidation receipt ($3.6-3.8B); insider-sharp, reads
      slowly at thumbnail size.
  🫥 dotted line face -- portfolios vanished; funny, but abstract.
  🧼 soap -- longs got washed out; trader slang, needs context.
  🛝 playground slide -- CHOSEN: the market took the slide today, -17%
      straight down with no brakes; funny, instantly legible, and a rare
      2021-release emoji, so the chance it is still unclaimed is far higher
      than any common pick.
"""
import os

EMOJI = "\U0001F6DD"  # 🛝 playground slide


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
