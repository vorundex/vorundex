#!/usr/bin/env python3
"""Vorundex (VRX) emission schedule.

Rules
-----
* Initial block reward: 80 VRX, paid 100% to the miner.
* Halving every 1,400,000 blocks (45 s blocks -> about 2 years per era).
* All arithmetic is done in integer base units (1 VRX = 100,000,000 units).
* At each halving the reward is shifted right by one bit, i.e. integer
  division by 2 with truncation, exactly like Bitcoin-derived code.
* Emission ends when the reward truncates to 0.

Usage:  python3 tools/emission.py [--csv]
"""
import sys

COIN = 100_000_000
INITIAL_REWARD = 80 * COIN
HALVING_INTERVAL = 1_400_000
BLOCK_TIME_S = 45


def subsidy(height):
    """Block reward in base units at a given height."""
    halvings = height // HALVING_INTERVAL
    if halvings >= 64:
        return 0
    return INITIAL_REWARD >> halvings


def eras():
    era = 0
    cumulative = 0
    while True:
        start = era * HALVING_INTERVAL
        reward = subsidy(start)
        if reward == 0:
            break
        era_total = reward * HALVING_INTERVAL
        cumulative += era_total
        yield era, start, reward, era_total, cumulative
        era += 1


def vrx(units):
    whole, frac = divmod(units, COIN)
    return f"{whole:,}.{frac:08d}"


def plain(units):
    whole, frac = divmod(units, COIN)
    return f"{whole}.{frac:08d}"


def max_supply_units():
    return sum(r * HALVING_INTERVAL for _, _, r, _, _ in eras())


def brute_force_check():
    """Sum the subsidy block by block for the first eras and compare."""
    total = 0
    h = 0
    checked_until = 3 * HALVING_INTERVAL
    while h < checked_until:
        total += subsidy(h)
        h += 1
    expected = sum(r * HALVING_INTERVAL for e, _, r, _, _ in eras() if e < 3)
    return total == expected


def main():
    rows = list(eras())
    if "--csv" in sys.argv:
        print("era,start_height,reward_vrx,era_total_vrx,cumulative_vrx")
        for era, start, reward, total, cum in rows:
            print(f"{era},{start},{plain(reward)},{plain(total)},{plain(cum)}")
        return
    years = HALVING_INTERVAL * BLOCK_TIME_S / (365.25 * 86400)
    print("Vorundex (VRX) emission schedule")
    print(f"Block time {BLOCK_TIME_S} s | reward {INITIAL_REWARD // COIN} VRX | "
          f"halving every {HALVING_INTERVAL:,} blocks (~{years:.2f} years)")
    print(f"{'Era':>3} {'Start height':>13} {'Reward (VRX)':>16} {'Era total (VRX)':>22} {'Cumulative (VRX)':>22}")
    for era, start, reward, total, cum in rows:
        print(f"{era:>3} {start:>13,} {vrx(reward):>16} {vrx(total):>22} {vrx(cum):>22}")
    total = rows[-1][4]
    print()
    print(f"Non-zero eras: {len(rows)} (0..{len(rows) - 1})")
    print(f"Max supply (base units): {total}")
    print(f"Max supply (VRX):        {vrx(total)}")
    print(f"Block-by-block check (eras 0-2): {'OK' if brute_force_check() else 'MISMATCH'}")


if __name__ == "__main__":
    main()
