# Vorundex Core for Windows — wallet guide

> **Status: coming soon.** The Windows wallet has not been released. This guide describes how it will be used once it is published on the [Releases page](https://github.com/vorundex/vorundex/releases). Linux, macOS and Android wallets are in development.

## 1. Where to get it

When the wallet is ready, the release archive and its SHA256 checksum will appear on:

https://github.com/vorundex/vorundex/releases

Do not use wallet files from other sites, chats or messages. Wallet version: **TBD**. Archive name: **TBD**. SHA256: **TBD**.

## 2. Check the download (once released)

In PowerShell:

```powershell
Get-FileHash .\<archive-name> -Algorithm SHA256
```

The printed hash must match the SHA256 published on the Releases page exactly. If it does not, delete the file.

Windows may show a SmartScreen notice for newly released, unsigned programs. Verify the checksum before deciding to run anything.

## 3. First start

1. Extract the archive to a folder of your choice.
2. Start the Vorundex Core Qt application.
3. Choose the data directory (default: `%APPDATA%\Vorundex`).
4. Let the wallet synchronize with the network. Before genesis this is not possible.

## 4. Create an address

Open **Receive**, enter a label and request a new address. Mainnet receiving addresses start with **v** (P2PKH) or **x** (P2SH). Use a `v...` address as the payout address in your miner or pool settings.

## 5. Back up the wallet

- Encrypt the wallet with a strong passphrase (**Settings → Encrypt Wallet**).
- Make a backup of `wallet.dat` and store it offline.
- Never share your passphrase, private keys or `wallet.dat`.

## 6. Sending

Mined coins become spendable after **80 confirmations**. Fees and other defaults will be documented with the release.
