# Vorundex (VRX) — FAQ

**What is Vorundex?**
A new proof-of-work cryptocurrency mined with GPUs using the KawPow algorithm.

**Which miners work with it?**
Any miner that supports KawPow: T-Rex, TeamRedMiner, SRBMiner-MULTI and kawpowminer.

**How fast are blocks?**
One block every 45 seconds on average.

**What is the block reward?**
80 VRX, and all of it goes to the miner. There is no developer fee and no premine.

**What is the maximum supply?**
223,999,999.81800000 VRX. The reward halves every 1,400,000 blocks (about every 2 years). See `tools/emission.py`.

**How does difficulty adjust?**
With LWMA-3, recalculated on every block.

**When can mined coins be spent?**
After 80 confirmations, which is about one hour.

**What do addresses look like?**
Mainnet P2PKH addresses start with `v`, P2SH addresses with `x`.

**Is there a wallet?**
Not yet. The Windows wallet is **coming soon** and will be posted on the [Releases page](https://github.com/vorundex/vorundex/releases) with a SHA256 checksum. Linux, macOS and Android versions are in development.

**When does the network launch?**
Genesis is TBD and will be announced at least 7 days before launch, together with the genesis time, hash and merkle root.

**Is there a premine, token sale or staking?**
No. No premine, no dev fee, no token sale, no masternodes and no staking. The genesis coinbase is unspendable.

**Can I trade VRX?**
Not at the moment. There is no exchange listing and no market price.
