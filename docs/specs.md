# Vorundex (VRX) — Network Specification

Status: **pre-genesis draft.** Every value marked `TBD` is a placeholder that will be published **at least 7 days before launch**. The Windows wallet is **coming soon**; no wallet binary has been released.

## 1. Overview

| Parameter | Value |
|---|---|
| Name | Vorundex |
| Ticker | VRX |
| Consensus | Proof of work |
| Hash algorithm | KawPow (Ravencoin-compatible; GPU mining) |
| Target block time | 45 seconds |
| Block reward | 80 VRX, 100% to the block miner |
| Halving interval | 1,400,000 blocks (≈ 2.00 years; 1,400,000 × 45 s = 729.17 days) |
| Maximum supply | **223,999,999.81800000 VRX** (22,399,999,981,800,000 base units) |
| Smallest unit | 0.00000001 VRX (8 decimals) |
| Difficulty adjustment | LWMA-3, every block |
| Coinbase maturity | 80 blocks |
| Premine | None |
| Developer fee | None |
| Token sale / ICO | None |
| Masternodes / Proof of stake | None |
| Genesis coinbase | Unspendable |
| Genesis time / hash / merkle root | TBD |

## 2. Ports and network magic

| | Mainnet | Testnet |
|---|---|---|
| P2P port | **26317** | **26327** |
| RPC port | **26318** | **26328** |
| Message start (magic) | `E3 56 52 58` | TBD (must differ from mainnet) |

## 3. Address format (Base58Check)

| Type | Decimal | Hex | Visible prefix |
|---|---|---|---|
| P2PKH — `PUBKEY_ADDRESS` | **132** | 0x84 | starts with **v** |
| P2SH — `SCRIPT_ADDRESS` | **137** | 0x89 | starts with **x** |
| Private key WIF — `SECRET_KEY` | **191** | 0xBF | compressed WIF starts with **V** |
| BIP32 public / private | 0x0488B21E / 0x0488ADE4 | — | standard `xpub` / `xprv` |

How the prefixes were checked (Base58Check = version byte + 20-byte hash160 + first 4 bytes of double SHA-256):

| Version | all-zero hash160 | all-0xFF hash160 | random hash160s starting with expected char |
|---|---|---|---|
| 132 | `v7ccyLM2ipAexDQSENy51Yvr5b1WsV3aCb` | `vWxDxSeKRzdXmeYXFoJPVgCdi6GTWvmBb4` | 5,000 / 5,000 start with `v` |
| 137 | `x8JdtsqUGiV33P6sMUdfSBHnE7JEUyxTaJ` | `xXeEsz8kytwurpExNtxyvJZZrcZAzv84CV` | 5,000 / 5,000 start with `x` |
| 191 (WIF, compressed) | — | — | 3,000 / 3,000 compressed keys start with `V` |

Example with hash160 `00112233445566778899aabbccddeeff00112233`:
- P2PKH (132): `v7cyVoCgPgtfWeSqK27H6mt859KoSu4HSJ`
- P2SH (137): `x8JzRLh7wbD3bp9GS7msXQF4DfcWwaNwmS`

All generated addresses are 34 characters long. The examples are for format illustration only and are not linked to any key. Bech32/segwit address support: TBD (depends on the final node codebase).

## 4. Consensus rules

- **KawPow** is used from block 1 onward; there is no earlier algorithm phase. It is the same ProgPoW-family algorithm Ravencoin uses, so existing KawPow miners work without modification.
- **DAG:** KawPow keeps the Ethash-style epoch DAG (7,500-block epochs). With 45-second blocks an epoch lasts about 3.9 days. Epoch 0 (launch) is about 1 GiB; the DAG grows by roughly 8 MiB per epoch, which works out to about 0.75 GiB per year. 4 GB cards therefore have a long runway. These are the standard KawPow constants and will be confirmed against the node source before genesis.
- **LWMA-3** difficulty retargeting runs on every block. Averaging window: TBD (proposed N = 90 blocks, final value after testnet).
- **Subsidy:** 80 VRX at genesis, halved by an integer right shift (truncation toward zero in base units) every 1,400,000 blocks until the reward becomes 0 (after era 32).
- **Coinbase maturity:** a coinbase output can be spent only after 80 confirmations.
- **Genesis coinbase** is not spendable and never enters the UTXO set.
- There is no premine, developer fee, founder allocation, masternode layer, staking or token sale.

## 5. Emission

Output of `python3 tools/emission.py` (integer base units, truncating halving):

```
Vorundex (VRX) emission schedule
Block time 45 s | reward 80 VRX | halving every 1,400,000 blocks (~2.00 years)
Era  Start height     Reward (VRX)        Era total (VRX)       Cumulative (VRX)
  0             0      80.00000000   112,000,000.00000000   112,000,000.00000000
  1     1,400,000      40.00000000    56,000,000.00000000   168,000,000.00000000
  2     2,800,000      20.00000000    28,000,000.00000000   196,000,000.00000000
  3     4,200,000      10.00000000    14,000,000.00000000   210,000,000.00000000
  4     5,600,000       5.00000000     7,000,000.00000000   217,000,000.00000000
  5     7,000,000       2.50000000     3,500,000.00000000   220,500,000.00000000
  6     8,400,000       1.25000000     1,750,000.00000000   222,250,000.00000000
  7     9,800,000       0.62500000       875,000.00000000   223,125,000.00000000
  8    11,200,000       0.31250000       437,500.00000000   223,562,500.00000000
  9    12,600,000       0.15625000       218,750.00000000   223,781,250.00000000
 10    14,000,000       0.07812500       109,375.00000000   223,890,625.00000000
 11    15,400,000       0.03906250        54,687.50000000   223,945,312.50000000
 12    16,800,000       0.01953125        27,343.75000000   223,972,656.25000000
 13    18,200,000       0.00976562        13,671.86800000   223,986,328.11800000
 14    19,600,000       0.00488281         6,835.93400000   223,993,164.05200000
 15    21,000,000       0.00244140         3,417.96000000   223,996,582.01200000
 16    22,400,000       0.00122070         1,708.98000000   223,998,290.99200000
 17    23,800,000       0.00061035           854.49000000   223,999,145.48200000
 18    25,200,000       0.00030517           427.23800000   223,999,572.72000000
 19    26,600,000       0.00015258           213.61200000   223,999,786.33200000
 20    28,000,000       0.00007629           106.80600000   223,999,893.13800000
 21    29,400,000       0.00003814            53.39600000   223,999,946.53400000
 22    30,800,000       0.00001907            26.69800000   223,999,973.23200000
 23    32,200,000       0.00000953            13.34200000   223,999,986.57400000
 24    33,600,000       0.00000476             6.66400000   223,999,993.23800000
 25    35,000,000       0.00000238             3.33200000   223,999,996.57000000
 26    36,400,000       0.00000119             1.66600000   223,999,998.23600000
 27    37,800,000       0.00000059             0.82600000   223,999,999.06200000
 28    39,200,000       0.00000029             0.40600000   223,999,999.46800000
 29    40,600,000       0.00000014             0.19600000   223,999,999.66400000
 30    42,000,000       0.00000007             0.09800000   223,999,999.76200000
 31    43,400,000       0.00000003             0.04200000   223,999,999.80400000
 32    44,800,000       0.00000001             0.01400000   223,999,999.81800000

Non-zero eras: 33 (0..32)
Max supply (base units): 22399999981800000
Max supply (VRX):        223,999,999.81800000
Block-by-block check (eras 0-2): OK
```

**Exact maximum supply: 223,999,999.81800000 VRX** — 22,399,999,981,800,000 base units, produced over 33 non-zero eras (0–32). Without truncation the geometric limit would be exactly 224,000,000 VRX; truncation removes 0.182 VRX.

## 6. Chain parameters snippet (Bitcoin Core style, illustrative)

```cpp
class CMainParams : public CChainParams {
public:
    CMainParams() {
        strNetworkID = "main";

        consensus.nSubsidyHalvingInterval = 1400000;
        consensus.nBlockReward            = 80 * COIN;
        consensus.nCoinbaseMaturity       = 80;
        consensus.nPowTargetSpacing       = 45;      // seconds
        consensus.nPowTargetTimespan      = 45;      // LWMA-3 retargets every block
        consensus.nLwmaAveragingWindow    = 90;      // TBD, final after testnet
        consensus.fPowAllowMinDifficultyBlocks = false;
        consensus.fPowNoRetargeting       = false;
        consensus.powLimit = uint256S("TBD_POW_LIMIT");
        consensus.nKawpowEpochLength      = 7500;    // KawPow from genesis

        pchMessageStart[0] = 0xe3;
        pchMessageStart[1] = 0x56;
        pchMessageStart[2] = 0x52;
        pchMessageStart[3] = 0x58;
        nDefaultPort = 26317;
        nRPCPort     = 26318;

        genesis = CreateGenesisBlock(
            /*nTime=*/TBD_GENESIS_TIME, /*nNonce64=*/TBD_NONCE, /*nNonce256=*/TBD_MIXHASH,
            /*nBits=*/TBD_BITS, /*nVersion=*/1, /*genesisReward=*/80 * COIN);
        consensus.hashGenesisBlock = genesis.GetHash();
        assert(consensus.hashGenesisBlock == uint256S("TBD_GENESIS_HASH"));
        assert(genesis.hashMerkleRoot     == uint256S("TBD_MERKLE_ROOT"));

        base58Prefixes[PUBKEY_ADDRESS] = std::vector<unsigned char>(1, 132);  // 'v'
        base58Prefixes[SCRIPT_ADDRESS] = std::vector<unsigned char>(1, 137);  // 'x'
        base58Prefixes[SECRET_KEY]     = std::vector<unsigned char>(1, 191);  // compressed WIF 'V'
        base58Prefixes[EXT_PUBLIC_KEY] = {0x04, 0x88, 0xB2, 0x1E};
        base58Prefixes[EXT_SECRET_KEY] = {0x04, 0x88, 0xAD, 0xE4};

        vSeeds.clear();   // TBD seed nodes
    }
};

class CTestNetParams : public CChainParams {
    // P2P 26327, RPC 26328, magic TBD (different from mainnet),
    // same base58 prefixes, separate genesis block (TBD).
};
```

## 7. Open placeholders

Listed in [PLACEHOLDERS.md](../PLACEHOLDERS.md): genesis time, genesis hash, merkle root, genesis nonce, powLimit, LWMA window, testnet magic, seed nodes, wallet version, wallet archive name, SHA256, pool address, security contact, Bitcointalk thread URL.
