# Mining Vorundex (VRX)

> Pre-launch note: the network has not started. Mining can begin only after genesis, which will be announced at least 7 days in advance. Pool addresses are **TBD**.

## What you need

- A GPU with enough memory for the KawPow DAG: about **1 GiB at launch**, growing slowly (roughly 8 MiB per 7,500-block epoch, about 0.75 GiB per year at 45-second blocks). Cards with 3 GB or more are fine at launch; 4 GB cards keep working for years.
- A KawPow miner: **T-Rex**, **TeamRedMiner**, **SRBMiner-MULTI** or **kawpowminer**.
- A Vorundex address starting with `v`. The Windows wallet is **coming soon**; addresses can be created once it is released.
- A pool (**TBD**) or your own node for solo mining (node release **TBD**).

## Before you start

1. Download your miner only from its official developer page.
2. Check that your GPU driver is current.
3. Keep an eye on temperatures; KawPow is memory-heavy and can run warm.

## Example commands

Replace `POOL_HOST:PORT` with the announced pool and `YOUR_VRX_ADDRESS` with your own `v...` address.

**T-Rex**
```bash
t-rex -a kawpow -o stratum+tcp://POOL_HOST:PORT -u YOUR_VRX_ADDRESS -p x
```

**TeamRedMiner**
```bash
teamredminer -a kawpow -o stratum+tcp://POOL_HOST:PORT -u YOUR_VRX_ADDRESS -p x
```

**SRBMiner-MULTI**
```bash
SRBMiner-MULTI --algorithm kawpow --pool POOL_HOST:PORT --wallet YOUR_VRX_ADDRESS --password x
```

**kawpowminer**
```bash
kawpowminer -U -P stratum+tcp://YOUR_VRX_ADDRESS.worker@POOL_HOST:PORT
```

## Network facts that matter for miners

| | |
|---|---|
| Block time | 45 seconds |
| Block reward | 80 VRX, 100% to the miner |
| Difficulty | LWMA-3, adjusted every block |
| Coinbase maturity | 80 blocks (about 1 hour) before a mined reward can be spent |
| Halving | every 1,400,000 blocks |

Because difficulty is recalculated every block, the network reacts quickly when hashrate joins or leaves. Pool payout rules are set by each pool and will be listed when pools are announced.

## Costs

Mining uses electricity and wears hardware. Vorundex is a new coin with no exchange listing and no market price, so compare your power cost with what you expect carefully.
