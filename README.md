<p align="center"><img src="assets/logo.png" alt="Vorundex logo" width="160"></p>

# Vorundex (VRX)

Vorundex is a new proof-of-work cryptocurrency that uses the **KawPow** algorithm, the same GPU algorithm as Ravencoin. It is mined with ordinary graphics cards and standard KawPow miners. Blocks arrive every **45 seconds**, and each block pays **80 VRX**, all of it to the miner who finds the block.

> **Status:** pre-launch. Genesis has not happened yet. The Windows wallet is **coming soon**; Linux, macOS and Android wallets are in development.

## Key parameters

| | |
|---|---|
| Algorithm | KawPow (GPU) |
| Block time | 45 s |
| Block reward | 80 VRX (100% to miner) |
| Halving | every 1,400,000 blocks (~2 years) |
| Maximum supply | 223,999,999.81800000 VRX |
| Difficulty | LWMA-3, retarget every block |
| Coinbase maturity | 80 blocks |
| Addresses | P2PKH begins with `v`, P2SH begins with `x` |
| Ports | P2P 26317 · RPC 26318 (testnet 26327 · 26328) |
| Network magic | `E3 56 52 58` |
| Distribution | no premine, no dev fee, no token sale, no masternodes, no staking |

Full details: [docs/specs.md](docs/specs.md).

## Wallet

| Platform | Status |
|---|---|
| Windows | **Coming soon** — will be published on the [Releases page](https://github.com/vorundex/vorundex/releases) with its SHA256 checksum |
| Linux, macOS, Android | In development |

Only files listed on the official Releases page will be genuine Vorundex builds. Anything offered elsewhere before that page lists a release is not from this project.

## Documentation

- [Network specification](docs/specs.md)
- [Mining guide](docs/mining-guide.md)
- [Windows wallet guide](docs/wallet-guide-windows.md) (wallet coming soon)
- [FAQ](docs/faq.md)
- [Roadmap](docs/roadmap.md)
- [Open placeholders](PLACEHOLDERS.md)

## Tools

`tools/emission.py` prints the complete emission schedule and the exact maximum supply:

```bash
python3 tools/emission.py
python3 tools/emission.py --csv
```

## Links

- Source: https://github.com/vorundex/vorundex
- Website: https://vorundex.github.io/

## License

[MIT](LICENSE) © 2026 Vorundex
