# Chain-scout tips of the day

> Maintained by `scripts/daily_update.py` (Daily Green automation) — one
> dated, non-empty AI-security / web3-wallet tip per day, rotated from the pool in
> `scripts/tips_pool.json`. Pause by creating a `.daily-pause` file in the
> repo root, or unload the scheduler job (see README, Daily Green).


## 2026-08-23 — Tip of the day: Dead tokens are free money for phishers

A token with no transfers in 30 days is 'dead' — yet it still shows a balance and a fake 'swap' button somewhere. Chain-scout scores dead tokens into rug exposure and dust exposure, because dead balances are precisely what phishing sites drain after a fresh approval.

> `chain-scout: dead_signal() window = 30 days`


## 2026-08-24 — Tip of the day: Your cost basis is not public — PnL tools must say so

Anyone claiming exact PnL from an address alone is guessing: cost basis lives off-chain (exchanges, wallets, tax records). Chain-scout only reports PnL where an entry price exists (demo wallets carry clearly-labeled demo entries); everything else is value-only. Treat 'AI PnL estimates' as entertainment, not tax advice.

> `chain-scout: estimate_pnl() skips tokens without basis`


## 2026-08-25 — Tip of the day: Whitelist your exchanges in the phishing scan

Inbound transfers from Binance/Coinbase hot wallets are normal activity; transfers from random EOA contracts are the airdrop-bait pattern. Chain-scout ships a small trusted-sender set (add your own via the fixture) and scores the share of unknown-sender inbound transfers in the last 30 days.

> `chain-scout: trust_senders in fixtures/demo_wallet.json`


## 2026-08-26 — Tip of the day: Decimals lie: check the token contract, not the label

A token with 6 decimals displays 1,000,000 units where one with 18 decimals shows 1,000,000,000,000,000,000 units of the same 'amount'. Scanners that ignore decimals produce fantasy valuations. Chain-scout always converts raw balances through the token's declared decimals before pricing.

> `chain-scout: TokenHolding.decimals drives all value math`


## 2026-08-27 — Tip of the day: Unlimited approval to a known router is still a risk

Infinite allowances to Uniswap/SushiSwap routers can't be drained by the router code today — but router upgrades, governance attacks and exploit chains make 'known and safe' a status that decays. Chain-scout downgrades router approvals to 'watch' and tells you to right-size them when convenient.

> `chain-scout: classify_approval() router branch -> 'watch'`


## 2026-08-28 — Tip of the day: Rainbow-phishing uses NFT approvals, not just ERC-20

setApprovalForAll is the ERC-721/1155 cousin of approve(): one signature and a marketplace contract can move every NFT you own. Chain-scout currently covers ERC-20; treat setApprovalForAll grants with the same paranoia and revoke them at the same cadence.

> `revoke.cash covers both token standards`


## 2026-08-29 — Tip of the day: A high risk score is a warning, not a verdict

Risk scores aggregate public-data signals and miss everything off-chain (who controls the deployer key, what the team is doing, regulatory status). Chain-scout's report always says so, and the score formula is printed inside the app — read it before you act on it.

> `chain-scout: 'How the score works' expander in app.py`


## 2026-08-30 — Tip of the day: Multichain wallets need per-chain scans

An approval on Ethereum says nothing about your Arbitrum or Polygon exposure: allowances are per-chain, per-token, per-spender. Chain-scout is Ethereum-first (Sepolia default) — add RPC endpoints for other chains and re-run the same heuristics per chain.

> `CHAIN_SCOUT_RPC_URL=https://… any chain's public RPC`


## 2026-08-31 — Tip of the day: Beware the 'verification' fake: verified code ≠ safe code

Scam tokens get their source verified on explorers too — verification only proves the deployed bytecode matches some source, not that the source is honest (hidden mint functions, blacklisted-router tax, owner-only transfers all verify fine). Don't let a green 'verified' checkmark replace your own flag checks.

> `chain-scout: treat holder/liquidity signals as primary, verified flag as noise`


## 2026-09-01 — Tip of the day: Keyless scanners are reproducible scanners

If a scanner needs your private API key, its results cannot be independently re-run — and 'trust me, I have the key' is exactly how scam tools operate. Chain-scout runs keyless (public RPC, free CoinGecko tier, bundled fixtures) so anyone can verify any report. Same logic applies to the tools you use.

> `python scripts/fetch_fixtures.py   # rebuilds the demo data`


## 2026-09-02 — Tip of the day: Fast-blockchain scams are faster — check time-to-rug

On chains with 2s blocks, a 'liquidity added, then removed within an hour' pattern is a rug you can watch in real time. For any token you buy on a fast chain, snapshot liquidity and top-10 holders when you enter, and diff them a week later. Chain-scout's fixture format makes such snapshots easy to persist.

> `chain-scout: run the scanner weekly, diff token_rug scores`


## 2026-09-03 — Tip of the day: The permission triage: revoke / reduce / keep

For every approval you find, pick a bucket: revoke now (EOA spender, known-bad, unlimited-on-unknown), reduce to a usable exact amount (routers you use monthly), keep only for actively-used core dapps. A monthly 10-minute triage removes 90% of wallet-drain surface.

> `chain-scout: Approvals tab verdicts sort straight into these buckets`


## 2026-09-04 — Tip of the day: Simulate before you sign — the free safety net

Tenderly Simulation, Fire (formerly Flashbots Protect), and wallet 'transaction preview' features execute a tx against a copy of chain state and show you the exact token deltas — before any gas is spent. Use them for anything an AI assistant suggested; simulations beat reading code for catching value-extraction tricks.

> `tenderly.co simulation of any approval/spend tx`


## 2026-09-05 — Tip of the day: Your scanner is only as good as its data freshness

Token prices, holder counts and approvals decay in hours. A report that says 'looks fine' from last week is a lie this week. Chain-scout stamps every snapshot with its timestamp and marks fixtures as static demo data — always check the stamp before trusting a cached report.

> `chain-scout: snapshot_ts in fixture meta + data_source label`


## 2026-09-06 — Tip of the day: Revoke unlimited allowances — the #1 wallet heist vector

Every `approve(token, spender, uint256.max)` you signed lets that spender drain the full token balance at any moment. Uniswap routers, bridges and 90% of dapps request them. Revoke anything you no longer use weekly (revoke.cash, etherscan token-approval checker, or a local script). Check your nonce-0 approval grants first — those never expire.

> `chain-scout: run app.py, open the Approvals tab, revoke every 'dangerous' row`


## 2026-09-07 — Tip of the day: An EOA spender with an allowance is a standing risk

Allowances should go to contracts, never to plain EOAs. A wallet that approved an EOA can have its balance pulled by a private key you don't control. Chain-scout flags any allowance whose spender has no code. If you ever see one in your own wallet, revoke it before you touch any other dapp.

> `python -c 'from chain_scout.heuristics import classify_approval; ...'`


## 2026-09-08 — Tip of the day: Airdrops are the bait, approvals are the hook

Dust and 'free' airdrops arrive from brand-new contracts precisely so you'll click: check the token page -> 'Approve to swap' -> sign a max-uint approval -> the airdrop contract or its 'migrate' frontend drains your real tokens. Treat any airdrop of a token you never bought as hostile until proven otherwise.

> `chain-scout: the Inbound tab labels unknown-sender transfers`


## 2026-09-09 — Tip of the day: Meme tokens with tiny holder counts are rug bait

A token with <2,500 holders, sub-$0.01 price and a top-10 concentration over 60% is statistically a pump-and-dump vehicle. You can't sell what nobody will buy — exit liquidity is the rug. Chain-scout's rug heuristics flag exactly this shape (holder proxy + concentration bands + liquidity ratio).

> `chain-scout: RUGX demo token shows score 0.76 for this pattern`


## 2026-09-10 — Tip of the day: Market cap vs liquidity: the 10x rule

If a token's market cap is more than ~10x its DEX liquidity, even a successful small exit crashes the price — the classic soft-rug. A 20x+ ratio means the 'value' only exists on paper. Chain-scout computes mcap/liquidity per token when the data is available and scores the ratio into the token rug score.

> `chain-scout: rug flag reason text shows the exact ratio band`


## 2026-09-11 — Tip of the day: AI phishing is now fully automated — verify before you sign

LLMs generate perfect fake dapp frontends, support chats and wallet-connect popups in seconds. The rule is unchanged: never sign a blind signature, never approve max-uint from a link in a DM, and always confirm the domain of the site that opened the signing window. 'The AI said it's fine' is not a security control.

> `bookmark only: your wallet's phishing list + chain-scout for leftovers`


## 2026-09-12 — Tip of the day: Testnet-first: scan Sepolia before you touch mainnet

Every scanner feature can be exercised on Sepolia with faucet tokens and zero financial risk. Chain-scout defaults to Sepolia for live scans; mainnet requires MAINNET_ALLOWED=1. Demo habits on testnets, then apply the same discipline on mainnet.

> `MAINNET_ALLOWED=1 streamlit run app.py   # only when you mean it`


## 2026-09-13 — Tip of the day: Holder concentration is the single best on-chain rug predictor

Top-10 holder share of a token supply tells you who can dump at will. 90%+ concentration = the team wallet is the market. Keyless APIs rarely expose top-10 lists, so chain-scout uses a holders-count proxy when needed — and always labels which source it used, so you know the confidence of the signal.

> `chain-scout: concentration_signal() bands in heuristics.py`


## 2026-09-14 — Tip of the day: Dead tokens are free money for phishers

A token with no transfers in 30 days is 'dead' — yet it still shows a balance and a fake 'swap' button somewhere. Chain-scout scores dead tokens into rug exposure and dust exposure, because dead balances are precisely what phishing sites drain after a fresh approval.

> `chain-scout: dead_signal() window = 30 days`


## 2026-09-15 — Tip of the day: Your cost basis is not public — PnL tools must say so

Anyone claiming exact PnL from an address alone is guessing: cost basis lives off-chain (exchanges, wallets, tax records). Chain-scout only reports PnL where an entry price exists (demo wallets carry clearly-labeled demo entries); everything else is value-only. Treat 'AI PnL estimates' as entertainment, not tax advice.

> `chain-scout: estimate_pnl() skips tokens without basis`


## 2026-09-16 — Tip of the day: Whitelist your exchanges in the phishing scan

Inbound transfers from Binance/Coinbase hot wallets are normal activity; transfers from random EOA contracts are the airdrop-bait pattern. Chain-scout ships a small trusted-sender set (add your own via the fixture) and scores the share of unknown-sender inbound transfers in the last 30 days.

> `chain-scout: trust_senders in fixtures/demo_wallet.json`


## 2026-09-17 — Tip of the day: Decimals lie: check the token contract, not the label

A token with 6 decimals displays 1,000,000 units where one with 18 decimals shows 1,000,000,000,000,000,000 units of the same 'amount'. Scanners that ignore decimals produce fantasy valuations. Chain-scout always converts raw balances through the token's declared decimals before pricing.

> `chain-scout: TokenHolding.decimals drives all value math`


## 2026-09-18 — Tip of the day: Unlimited approval to a known router is still a risk

Infinite allowances to Uniswap/SushiSwap routers can't be drained by the router code today — but router upgrades, governance attacks and exploit chains make 'known and safe' a status that decays. Chain-scout downgrades router approvals to 'watch' and tells you to right-size them when convenient.

> `chain-scout: classify_approval() router branch -> 'watch'`


## 2026-09-19 — Tip of the day: Rainbow-phishing uses NFT approvals, not just ERC-20

setApprovalForAll is the ERC-721/1155 cousin of approve(): one signature and a marketplace contract can move every NFT you own. Chain-scout currently covers ERC-20; treat setApprovalForAll grants with the same paranoia and revoke them at the same cadence.

> `revoke.cash covers both token standards`


## 2026-09-20 — Tip of the day: A high risk score is a warning, not a verdict

Risk scores aggregate public-data signals and miss everything off-chain (who controls the deployer key, what the team is doing, regulatory status). Chain-scout's report always says so, and the score formula is printed inside the app — read it before you act on it.

> `chain-scout: 'How the score works' expander in app.py`


## 2026-09-21 — Tip of the day: Multichain wallets need per-chain scans

An approval on Ethereum says nothing about your Arbitrum or Polygon exposure: allowances are per-chain, per-token, per-spender. Chain-scout is Ethereum-first (Sepolia default) — add RPC endpoints for other chains and re-run the same heuristics per chain.

> `CHAIN_SCOUT_RPC_URL=https://… any chain's public RPC`


## 2026-09-22 — Tip of the day: Beware the 'verification' fake: verified code ≠ safe code

Scam tokens get their source verified on explorers too — verification only proves the deployed bytecode matches some source, not that the source is honest (hidden mint functions, blacklisted-router tax, owner-only transfers all verify fine). Don't let a green 'verified' checkmark replace your own flag checks.

> `chain-scout: treat holder/liquidity signals as primary, verified flag as noise`


## 2026-09-23 — Tip of the day: Keyless scanners are reproducible scanners

If a scanner needs your private API key, its results cannot be independently re-run — and 'trust me, I have the key' is exactly how scam tools operate. Chain-scout runs keyless (public RPC, free CoinGecko tier, bundled fixtures) so anyone can verify any report. Same logic applies to the tools you use.

> `python scripts/fetch_fixtures.py   # rebuilds the demo data`


## 2026-09-24 — Tip of the day: Fast-blockchain scams are faster — check time-to-rug

On chains with 2s blocks, a 'liquidity added, then removed within an hour' pattern is a rug you can watch in real time. For any token you buy on a fast chain, snapshot liquidity and top-10 holders when you enter, and diff them a week later. Chain-scout's fixture format makes such snapshots easy to persist.

> `chain-scout: run the scanner weekly, diff token_rug scores`


## 2026-09-25 — Tip of the day: The permission triage: revoke / reduce / keep

For every approval you find, pick a bucket: revoke now (EOA spender, known-bad, unlimited-on-unknown), reduce to a usable exact amount (routers you use monthly), keep only for actively-used core dapps. A monthly 10-minute triage removes 90% of wallet-drain surface.

> `chain-scout: Approvals tab verdicts sort straight into these buckets`


## 2026-09-26 — Tip of the day: Simulate before you sign — the free safety net

Tenderly Simulation, Fire (formerly Flashbots Protect), and wallet 'transaction preview' features execute a tx against a copy of chain state and show you the exact token deltas — before any gas is spent. Use them for anything an AI assistant suggested; simulations beat reading code for catching value-extraction tricks.

> `tenderly.co simulation of any approval/spend tx`


## 2026-09-27 — Tip of the day: Your scanner is only as good as its data freshness

Token prices, holder counts and approvals decay in hours. A report that says 'looks fine' from last week is a lie this week. Chain-scout stamps every snapshot with its timestamp and marks fixtures as static demo data — always check the stamp before trusting a cached report.

> `chain-scout: snapshot_ts in fixture meta + data_source label`


## 2026-09-28 — Tip of the day: Revoke unlimited allowances — the #1 wallet heist vector

Every `approve(token, spender, uint256.max)` you signed lets that spender drain the full token balance at any moment. Uniswap routers, bridges and 90% of dapps request them. Revoke anything you no longer use weekly (revoke.cash, etherscan token-approval checker, or a local script). Check your nonce-0 approval grants first — those never expire.

> `chain-scout: run app.py, open the Approvals tab, revoke every 'dangerous' row`


## 2026-09-29 — Tip of the day: An EOA spender with an allowance is a standing risk

Allowances should go to contracts, never to plain EOAs. A wallet that approved an EOA can have its balance pulled by a private key you don't control. Chain-scout flags any allowance whose spender has no code. If you ever see one in your own wallet, revoke it before you touch any other dapp.

> `python -c 'from chain_scout.heuristics import classify_approval; ...'`


## 2026-09-30 — Tip of the day: Airdrops are the bait, approvals are the hook

Dust and 'free' airdrops arrive from brand-new contracts precisely so you'll click: check the token page -> 'Approve to swap' -> sign a max-uint approval -> the airdrop contract or its 'migrate' frontend drains your real tokens. Treat any airdrop of a token you never bought as hostile until proven otherwise.

> `chain-scout: the Inbound tab labels unknown-sender transfers`


## 2026-10-01 — Tip of the day: Meme tokens with tiny holder counts are rug bait

A token with <2,500 holders, sub-$0.01 price and a top-10 concentration over 60% is statistically a pump-and-dump vehicle. You can't sell what nobody will buy — exit liquidity is the rug. Chain-scout's rug heuristics flag exactly this shape (holder proxy + concentration bands + liquidity ratio).

> `chain-scout: RUGX demo token shows score 0.76 for this pattern`


## 2026-10-02 — Tip of the day: Market cap vs liquidity: the 10x rule

If a token's market cap is more than ~10x its DEX liquidity, even a successful small exit crashes the price — the classic soft-rug. A 20x+ ratio means the 'value' only exists on paper. Chain-scout computes mcap/liquidity per token when the data is available and scores the ratio into the token rug score.

> `chain-scout: rug flag reason text shows the exact ratio band`


## 2026-10-03 — Tip of the day: AI phishing is now fully automated — verify before you sign

LLMs generate perfect fake dapp frontends, support chats and wallet-connect popups in seconds. The rule is unchanged: never sign a blind signature, never approve max-uint from a link in a DM, and always confirm the domain of the site that opened the signing window. 'The AI said it's fine' is not a security control.

> `bookmark only: your wallet's phishing list + chain-scout for leftovers`


## 2026-10-04 — Tip of the day: Testnet-first: scan Sepolia before you touch mainnet

Every scanner feature can be exercised on Sepolia with faucet tokens and zero financial risk. Chain-scout defaults to Sepolia for live scans; mainnet requires MAINNET_ALLOWED=1. Demo habits on testnets, then apply the same discipline on mainnet.

> `MAINNET_ALLOWED=1 streamlit run app.py   # only when you mean it`


## 2026-10-06 — Tip of the day: Dead tokens are free money for phishers

A token with no transfers in 30 days is 'dead' — yet it still shows a balance and a fake 'swap' button somewhere. Chain-scout scores dead tokens into rug exposure and dust exposure, because dead balances are precisely what phishing sites drain after a fresh approval.

> `chain-scout: dead_signal() window = 30 days`


## 2026-10-07 — Tip of the day: Your cost basis is not public — PnL tools must say so

Anyone claiming exact PnL from an address alone is guessing: cost basis lives off-chain (exchanges, wallets, tax records). Chain-scout only reports PnL where an entry price exists (demo wallets carry clearly-labeled demo entries); everything else is value-only. Treat 'AI PnL estimates' as entertainment, not tax advice.

> `chain-scout: estimate_pnl() skips tokens without basis`


## 2026-10-08 — Tip of the day: Whitelist your exchanges in the phishing scan

Inbound transfers from Binance/Coinbase hot wallets are normal activity; transfers from random EOA contracts are the airdrop-bait pattern. Chain-scout ships a small trusted-sender set (add your own via the fixture) and scores the share of unknown-sender inbound transfers in the last 30 days.

> `chain-scout: trust_senders in fixtures/demo_wallet.json`


## 2026-10-09 — Tip of the day: Decimals lie: check the token contract, not the label

A token with 6 decimals displays 1,000,000 units where one with 18 decimals shows 1,000,000,000,000,000,000 units of the same 'amount'. Scanners that ignore decimals produce fantasy valuations. Chain-scout always converts raw balances through the token's declared decimals before pricing.

> `chain-scout: TokenHolding.decimals drives all value math`


## 2026-10-10 — Tip of the day: Unlimited approval to a known router is still a risk

Infinite allowances to Uniswap/SushiSwap routers can't be drained by the router code today — but router upgrades, governance attacks and exploit chains make 'known and safe' a status that decays. Chain-scout downgrades router approvals to 'watch' and tells you to right-size them when convenient.

> `chain-scout: classify_approval() router branch -> 'watch'`


## 2026-10-11 — Tip of the day: Rainbow-phishing uses NFT approvals, not just ERC-20

setApprovalForAll is the ERC-721/1155 cousin of approve(): one signature and a marketplace contract can move every NFT you own. Chain-scout currently covers ERC-20; treat setApprovalForAll grants with the same paranoia and revoke them at the same cadence.

> `revoke.cash covers both token standards`


## 2026-10-12 — Tip of the day: A high risk score is a warning, not a verdict

Risk scores aggregate public-data signals and miss everything off-chain (who controls the deployer key, what the team is doing, regulatory status). Chain-scout's report always says so, and the score formula is printed inside the app — read it before you act on it.

> `chain-scout: 'How the score works' expander in app.py`


## 2026-10-13 — Tip of the day: Multichain wallets need per-chain scans

An approval on Ethereum says nothing about your Arbitrum or Polygon exposure: allowances are per-chain, per-token, per-spender. Chain-scout is Ethereum-first (Sepolia default) — add RPC endpoints for other chains and re-run the same heuristics per chain.

> `CHAIN_SCOUT_RPC_URL=https://… any chain's public RPC`


## 2026-10-14 — Tip of the day: Beware the 'verification' fake: verified code ≠ safe code

Scam tokens get their source verified on explorers too — verification only proves the deployed bytecode matches some source, not that the source is honest (hidden mint functions, blacklisted-router tax, owner-only transfers all verify fine). Don't let a green 'verified' checkmark replace your own flag checks.

> `chain-scout: treat holder/liquidity signals as primary, verified flag as noise`


## 2026-10-15 — Tip of the day: Keyless scanners are reproducible scanners

If a scanner needs your private API key, its results cannot be independently re-run — and 'trust me, I have the key' is exactly how scam tools operate. Chain-scout runs keyless (public RPC, free CoinGecko tier, bundled fixtures) so anyone can verify any report. Same logic applies to the tools you use.

> `python scripts/fetch_fixtures.py   # rebuilds the demo data`


## 2026-10-16 — Tip of the day: Fast-blockchain scams are faster — check time-to-rug

On chains with 2s blocks, a 'liquidity added, then removed within an hour' pattern is a rug you can watch in real time. For any token you buy on a fast chain, snapshot liquidity and top-10 holders when you enter, and diff them a week later. Chain-scout's fixture format makes such snapshots easy to persist.

> `chain-scout: run the scanner weekly, diff token_rug scores`


## 2026-10-17 — Tip of the day: The permission triage: revoke / reduce / keep

For every approval you find, pick a bucket: revoke now (EOA spender, known-bad, unlimited-on-unknown), reduce to a usable exact amount (routers you use monthly), keep only for actively-used core dapps. A monthly 10-minute triage removes 90% of wallet-drain surface.

> `chain-scout: Approvals tab verdicts sort straight into these buckets`


## 2026-10-18 — Tip of the day: Simulate before you sign — the free safety net

Tenderly Simulation, Fire (formerly Flashbots Protect), and wallet 'transaction preview' features execute a tx against a copy of chain state and show you the exact token deltas — before any gas is spent. Use them for anything an AI assistant suggested; simulations beat reading code for catching value-extraction tricks.

> `tenderly.co simulation of any approval/spend tx`


## 2026-10-19 — Tip of the day: Your scanner is only as good as its data freshness

Token prices, holder counts and approvals decay in hours. A report that says 'looks fine' from last week is a lie this week. Chain-scout stamps every snapshot with its timestamp and marks fixtures as static demo data — always check the stamp before trusting a cached report.

> `chain-scout: snapshot_ts in fixture meta + data_source label`


## 2026-10-20 — Tip of the day: Revoke unlimited allowances — the #1 wallet heist vector

Every `approve(token, spender, uint256.max)` you signed lets that spender drain the full token balance at any moment. Uniswap routers, bridges and 90% of dapps request them. Revoke anything you no longer use weekly (revoke.cash, etherscan token-approval checker, or a local script). Check your nonce-0 approval grants first — those never expire.

> `chain-scout: run app.py, open the Approvals tab, revoke every 'dangerous' row`


## 2026-10-21 — Tip of the day: An EOA spender with an allowance is a standing risk

Allowances should go to contracts, never to plain EOAs. A wallet that approved an EOA can have its balance pulled by a private key you don't control. Chain-scout flags any allowance whose spender has no code. If you ever see one in your own wallet, revoke it before you touch any other dapp.

> `python -c 'from chain_scout.heuristics import classify_approval; ...'`


## 2026-10-22 — Tip of the day: Airdrops are the bait, approvals are the hook

Dust and 'free' airdrops arrive from brand-new contracts precisely so you'll click: check the token page -> 'Approve to swap' -> sign a max-uint approval -> the airdrop contract or its 'migrate' frontend drains your real tokens. Treat any airdrop of a token you never bought as hostile until proven otherwise.

> `chain-scout: the Inbound tab labels unknown-sender transfers`


## 2026-10-23 — Tip of the day: Meme tokens with tiny holder counts are rug bait

A token with <2,500 holders, sub-$0.01 price and a top-10 concentration over 60% is statistically a pump-and-dump vehicle. You can't sell what nobody will buy — exit liquidity is the rug. Chain-scout's rug heuristics flag exactly this shape (holder proxy + concentration bands + liquidity ratio).

> `chain-scout: RUGX demo token shows score 0.76 for this pattern`


## 2026-10-24 — Tip of the day: Market cap vs liquidity: the 10x rule

If a token's market cap is more than ~10x its DEX liquidity, even a successful small exit crashes the price — the classic soft-rug. A 20x+ ratio means the 'value' only exists on paper. Chain-scout computes mcap/liquidity per token when the data is available and scores the ratio into the token rug score.

> `chain-scout: rug flag reason text shows the exact ratio band`


## 2026-10-25 — Tip of the day: AI phishing is now fully automated — verify before you sign

LLMs generate perfect fake dapp frontends, support chats and wallet-connect popups in seconds. The rule is unchanged: never sign a blind signature, never approve max-uint from a link in a DM, and always confirm the domain of the site that opened the signing window. 'The AI said it's fine' is not a security control.

> `bookmark only: your wallet's phishing list + chain-scout for leftovers`


## 2026-10-26 — Tip of the day: Testnet-first: scan Sepolia before you touch mainnet

Every scanner feature can be exercised on Sepolia with faucet tokens and zero financial risk. Chain-scout defaults to Sepolia for live scans; mainnet requires MAINNET_ALLOWED=1. Demo habits on testnets, then apply the same discipline on mainnet.

> `MAINNET_ALLOWED=1 streamlit run app.py   # only when you mean it`


## 2026-10-27 — Tip of the day: Holder concentration is the single best on-chain rug predictor

Top-10 holder share of a token supply tells you who can dump at will. 90%+ concentration = the team wallet is the market. Keyless APIs rarely expose top-10 lists, so chain-scout uses a holders-count proxy when needed — and always labels which source it used, so you know the confidence of the signal.

> `chain-scout: concentration_signal() bands in heuristics.py`


## 2026-10-28 — Tip of the day: Dead tokens are free money for phishers

A token with no transfers in 30 days is 'dead' — yet it still shows a balance and a fake 'swap' button somewhere. Chain-scout scores dead tokens into rug exposure and dust exposure, because dead balances are precisely what phishing sites drain after a fresh approval.

> `chain-scout: dead_signal() window = 30 days`


## 2026-10-29 — Tip of the day: Your cost basis is not public — PnL tools must say so

Anyone claiming exact PnL from an address alone is guessing: cost basis lives off-chain (exchanges, wallets, tax records). Chain-scout only reports PnL where an entry price exists (demo wallets carry clearly-labeled demo entries); everything else is value-only. Treat 'AI PnL estimates' as entertainment, not tax advice.

> `chain-scout: estimate_pnl() skips tokens without basis`


## 2026-10-30 — Tip of the day: Whitelist your exchanges in the phishing scan

Inbound transfers from Binance/Coinbase hot wallets are normal activity; transfers from random EOA contracts are the airdrop-bait pattern. Chain-scout ships a small trusted-sender set (add your own via the fixture) and scores the share of unknown-sender inbound transfers in the last 30 days.

> `chain-scout: trust_senders in fixtures/demo_wallet.json`


## 2026-10-31 — Tip of the day: Decimals lie: check the token contract, not the label

A token with 6 decimals displays 1,000,000 units where one with 18 decimals shows 1,000,000,000,000,000,000 units of the same 'amount'. Scanners that ignore decimals produce fantasy valuations. Chain-scout always converts raw balances through the token's declared decimals before pricing.

> `chain-scout: TokenHolding.decimals drives all value math`


## 2026-11-01 — Tip of the day: Unlimited approval to a known router is still a risk

Infinite allowances to Uniswap/SushiSwap routers can't be drained by the router code today — but router upgrades, governance attacks and exploit chains make 'known and safe' a status that decays. Chain-scout downgrades router approvals to 'watch' and tells you to right-size them when convenient.

> `chain-scout: classify_approval() router branch -> 'watch'`


## 2026-11-02 — Tip of the day: Rainbow-phishing uses NFT approvals, not just ERC-20

setApprovalForAll is the ERC-721/1155 cousin of approve(): one signature and a marketplace contract can move every NFT you own. Chain-scout currently covers ERC-20; treat setApprovalForAll grants with the same paranoia and revoke them at the same cadence.

> `revoke.cash covers both token standards`


## 2026-11-03 — Tip of the day: A high risk score is a warning, not a verdict

Risk scores aggregate public-data signals and miss everything off-chain (who controls the deployer key, what the team is doing, regulatory status). Chain-scout's report always says so, and the score formula is printed inside the app — read it before you act on it.

> `chain-scout: 'How the score works' expander in app.py`


## 2026-11-04 — Tip of the day: Multichain wallets need per-chain scans

An approval on Ethereum says nothing about your Arbitrum or Polygon exposure: allowances are per-chain, per-token, per-spender. Chain-scout is Ethereum-first (Sepolia default) — add RPC endpoints for other chains and re-run the same heuristics per chain.

> `CHAIN_SCOUT_RPC_URL=https://… any chain's public RPC`


## 2026-11-05 — Tip of the day: Beware the 'verification' fake: verified code ≠ safe code

Scam tokens get their source verified on explorers too — verification only proves the deployed bytecode matches some source, not that the source is honest (hidden mint functions, blacklisted-router tax, owner-only transfers all verify fine). Don't let a green 'verified' checkmark replace your own flag checks.

> `chain-scout: treat holder/liquidity signals as primary, verified flag as noise`


## 2026-11-06 — Tip of the day: Keyless scanners are reproducible scanners

If a scanner needs your private API key, its results cannot be independently re-run — and 'trust me, I have the key' is exactly how scam tools operate. Chain-scout runs keyless (public RPC, free CoinGecko tier, bundled fixtures) so anyone can verify any report. Same logic applies to the tools you use.

> `python scripts/fetch_fixtures.py   # rebuilds the demo data`


## 2026-11-07 — Tip of the day: Fast-blockchain scams are faster — check time-to-rug

On chains with 2s blocks, a 'liquidity added, then removed within an hour' pattern is a rug you can watch in real time. For any token you buy on a fast chain, snapshot liquidity and top-10 holders when you enter, and diff them a week later. Chain-scout's fixture format makes such snapshots easy to persist.

> `chain-scout: run the scanner weekly, diff token_rug scores`


## 2026-11-08 — Tip of the day: The permission triage: revoke / reduce / keep

For every approval you find, pick a bucket: revoke now (EOA spender, known-bad, unlimited-on-unknown), reduce to a usable exact amount (routers you use monthly), keep only for actively-used core dapps. A monthly 10-minute triage removes 90% of wallet-drain surface.

> `chain-scout: Approvals tab verdicts sort straight into these buckets`


## 2026-11-09 — Tip of the day: Simulate before you sign — the free safety net

Tenderly Simulation, Fire (formerly Flashbots Protect), and wallet 'transaction preview' features execute a tx against a copy of chain state and show you the exact token deltas — before any gas is spent. Use them for anything an AI assistant suggested; simulations beat reading code for catching value-extraction tricks.

> `tenderly.co simulation of any approval/spend tx`


## 2026-11-10 — Tip of the day: Your scanner is only as good as its data freshness

Token prices, holder counts and approvals decay in hours. A report that says 'looks fine' from last week is a lie this week. Chain-scout stamps every snapshot with its timestamp and marks fixtures as static demo data — always check the stamp before trusting a cached report.

> `chain-scout: snapshot_ts in fixture meta + data_source label`


## 2026-11-11 — Tip of the day: Revoke unlimited allowances — the #1 wallet heist vector

Every `approve(token, spender, uint256.max)` you signed lets that spender drain the full token balance at any moment. Uniswap routers, bridges and 90% of dapps request them. Revoke anything you no longer use weekly (revoke.cash, etherscan token-approval checker, or a local script). Check your nonce-0 approval grants first — those never expire.

> `chain-scout: run app.py, open the Approvals tab, revoke every 'dangerous' row`


## 2026-11-12 — Tip of the day: An EOA spender with an allowance is a standing risk

Allowances should go to contracts, never to plain EOAs. A wallet that approved an EOA can have its balance pulled by a private key you don't control. Chain-scout flags any allowance whose spender has no code. If you ever see one in your own wallet, revoke it before you touch any other dapp.

> `python -c 'from chain_scout.heuristics import classify_approval; ...'`


## 2026-11-13 — Tip of the day: Airdrops are the bait, approvals are the hook

Dust and 'free' airdrops arrive from brand-new contracts precisely so you'll click: check the token page -> 'Approve to swap' -> sign a max-uint approval -> the airdrop contract or its 'migrate' frontend drains your real tokens. Treat any airdrop of a token you never bought as hostile until proven otherwise.

> `chain-scout: the Inbound tab labels unknown-sender transfers`


## 2026-11-14 — Tip of the day: Meme tokens with tiny holder counts are rug bait

A token with <2,500 holders, sub-$0.01 price and a top-10 concentration over 60% is statistically a pump-and-dump vehicle. You can't sell what nobody will buy — exit liquidity is the rug. Chain-scout's rug heuristics flag exactly this shape (holder proxy + concentration bands + liquidity ratio).

> `chain-scout: RUGX demo token shows score 0.76 for this pattern`


## 2026-11-15 — Tip of the day: Market cap vs liquidity: the 10x rule

If a token's market cap is more than ~10x its DEX liquidity, even a successful small exit crashes the price — the classic soft-rug. A 20x+ ratio means the 'value' only exists on paper. Chain-scout computes mcap/liquidity per token when the data is available and scores the ratio into the token rug score.

> `chain-scout: rug flag reason text shows the exact ratio band`


## 2026-11-16 — Tip of the day: AI phishing is now fully automated — verify before you sign

LLMs generate perfect fake dapp frontends, support chats and wallet-connect popups in seconds. The rule is unchanged: never sign a blind signature, never approve max-uint from a link in a DM, and always confirm the domain of the site that opened the signing window. 'The AI said it's fine' is not a security control.

> `bookmark only: your wallet's phishing list + chain-scout for leftovers`


## 2026-11-17 — Tip of the day: Testnet-first: scan Sepolia before you touch mainnet

Every scanner feature can be exercised on Sepolia with faucet tokens and zero financial risk. Chain-scout defaults to Sepolia for live scans; mainnet requires MAINNET_ALLOWED=1. Demo habits on testnets, then apply the same discipline on mainnet.

> `MAINNET_ALLOWED=1 streamlit run app.py   # only when you mean it`


## 2026-11-18 — Tip of the day: Holder concentration is the single best on-chain rug predictor

Top-10 holder share of a token supply tells you who can dump at will. 90%+ concentration = the team wallet is the market. Keyless APIs rarely expose top-10 lists, so chain-scout uses a holders-count proxy when needed — and always labels which source it used, so you know the confidence of the signal.

> `chain-scout: concentration_signal() bands in heuristics.py`


## 2026-11-19 — Tip of the day: Dead tokens are free money for phishers

A token with no transfers in 30 days is 'dead' — yet it still shows a balance and a fake 'swap' button somewhere. Chain-scout scores dead tokens into rug exposure and dust exposure, because dead balances are precisely what phishing sites drain after a fresh approval.

> `chain-scout: dead_signal() window = 30 days`


## 2026-11-20 — Tip of the day: Your cost basis is not public — PnL tools must say so

Anyone claiming exact PnL from an address alone is guessing: cost basis lives off-chain (exchanges, wallets, tax records). Chain-scout only reports PnL where an entry price exists (demo wallets carry clearly-labeled demo entries); everything else is value-only. Treat 'AI PnL estimates' as entertainment, not tax advice.

> `chain-scout: estimate_pnl() skips tokens without basis`


## 2026-11-21 — Tip of the day: Whitelist your exchanges in the phishing scan

Inbound transfers from Binance/Coinbase hot wallets are normal activity; transfers from random EOA contracts are the airdrop-bait pattern. Chain-scout ships a small trusted-sender set (add your own via the fixture) and scores the share of unknown-sender inbound transfers in the last 30 days.

> `chain-scout: trust_senders in fixtures/demo_wallet.json`


## 2026-11-22 — Tip of the day: Decimals lie: check the token contract, not the label

A token with 6 decimals displays 1,000,000 units where one with 18 decimals shows 1,000,000,000,000,000,000 units of the same 'amount'. Scanners that ignore decimals produce fantasy valuations. Chain-scout always converts raw balances through the token's declared decimals before pricing.

> `chain-scout: TokenHolding.decimals drives all value math`


## 2026-11-23 — Tip of the day: Unlimited approval to a known router is still a risk

Infinite allowances to Uniswap/SushiSwap routers can't be drained by the router code today — but router upgrades, governance attacks and exploit chains make 'known and safe' a status that decays. Chain-scout downgrades router approvals to 'watch' and tells you to right-size them when convenient.

> `chain-scout: classify_approval() router branch -> 'watch'`


## 2026-11-24 — Tip of the day: Rainbow-phishing uses NFT approvals, not just ERC-20

setApprovalForAll is the ERC-721/1155 cousin of approve(): one signature and a marketplace contract can move every NFT you own. Chain-scout currently covers ERC-20; treat setApprovalForAll grants with the same paranoia and revoke them at the same cadence.

> `revoke.cash covers both token standards`


## 2026-11-25 — Tip of the day: A high risk score is a warning, not a verdict

Risk scores aggregate public-data signals and miss everything off-chain (who controls the deployer key, what the team is doing, regulatory status). Chain-scout's report always says so, and the score formula is printed inside the app — read it before you act on it.

> `chain-scout: 'How the score works' expander in app.py`


## 2026-11-26 — Tip of the day: Multichain wallets need per-chain scans

An approval on Ethereum says nothing about your Arbitrum or Polygon exposure: allowances are per-chain, per-token, per-spender. Chain-scout is Ethereum-first (Sepolia default) — add RPC endpoints for other chains and re-run the same heuristics per chain.

> `CHAIN_SCOUT_RPC_URL=https://… any chain's public RPC`


## 2026-11-27 — Tip of the day: Beware the 'verification' fake: verified code ≠ safe code

Scam tokens get their source verified on explorers too — verification only proves the deployed bytecode matches some source, not that the source is honest (hidden mint functions, blacklisted-router tax, owner-only transfers all verify fine). Don't let a green 'verified' checkmark replace your own flag checks.

> `chain-scout: treat holder/liquidity signals as primary, verified flag as noise`


## 2026-11-28 — Tip of the day: Keyless scanners are reproducible scanners

If a scanner needs your private API key, its results cannot be independently re-run — and 'trust me, I have the key' is exactly how scam tools operate. Chain-scout runs keyless (public RPC, free CoinGecko tier, bundled fixtures) so anyone can verify any report. Same logic applies to the tools you use.

> `python scripts/fetch_fixtures.py   # rebuilds the demo data`


## 2026-11-29 — Tip of the day: Fast-blockchain scams are faster — check time-to-rug

On chains with 2s blocks, a 'liquidity added, then removed within an hour' pattern is a rug you can watch in real time. For any token you buy on a fast chain, snapshot liquidity and top-10 holders when you enter, and diff them a week later. Chain-scout's fixture format makes such snapshots easy to persist.

> `chain-scout: run the scanner weekly, diff token_rug scores`


## 2026-11-30 — Tip of the day: The permission triage: revoke / reduce / keep

For every approval you find, pick a bucket: revoke now (EOA spender, known-bad, unlimited-on-unknown), reduce to a usable exact amount (routers you use monthly), keep only for actively-used core dapps. A monthly 10-minute triage removes 90% of wallet-drain surface.

> `chain-scout: Approvals tab verdicts sort straight into these buckets`


## 2026-12-01 — Tip of the day: Simulate before you sign — the free safety net

Tenderly Simulation, Fire (formerly Flashbots Protect), and wallet 'transaction preview' features execute a tx against a copy of chain state and show you the exact token deltas — before any gas is spent. Use them for anything an AI assistant suggested; simulations beat reading code for catching value-extraction tricks.

> `tenderly.co simulation of any approval/spend tx`


## 2026-12-02 — Tip of the day: Your scanner is only as good as its data freshness

Token prices, holder counts and approvals decay in hours. A report that says 'looks fine' from last week is a lie this week. Chain-scout stamps every snapshot with its timestamp and marks fixtures as static demo data — always check the stamp before trusting a cached report.

> `chain-scout: snapshot_ts in fixture meta + data_source label`


## 2026-12-03 — Tip of the day: Revoke unlimited allowances — the #1 wallet heist vector

Every `approve(token, spender, uint256.max)` you signed lets that spender drain the full token balance at any moment. Uniswap routers, bridges and 90% of dapps request them. Revoke anything you no longer use weekly (revoke.cash, etherscan token-approval checker, or a local script). Check your nonce-0 approval grants first — those never expire.

> `chain-scout: run app.py, open the Approvals tab, revoke every 'dangerous' row`


## 2026-12-04 — Tip of the day: An EOA spender with an allowance is a standing risk

Allowances should go to contracts, never to plain EOAs. A wallet that approved an EOA can have its balance pulled by a private key you don't control. Chain-scout flags any allowance whose spender has no code. If you ever see one in your own wallet, revoke it before you touch any other dapp.

> `python -c 'from chain_scout.heuristics import classify_approval; ...'`


## 2026-12-05 — Tip of the day: Airdrops are the bait, approvals are the hook

Dust and 'free' airdrops arrive from brand-new contracts precisely so you'll click: check the token page -> 'Approve to swap' -> sign a max-uint approval -> the airdrop contract or its 'migrate' frontend drains your real tokens. Treat any airdrop of a token you never bought as hostile until proven otherwise.

> `chain-scout: the Inbound tab labels unknown-sender transfers`


## 2026-12-06 — Tip of the day: Meme tokens with tiny holder counts are rug bait

A token with <2,500 holders, sub-$0.01 price and a top-10 concentration over 60% is statistically a pump-and-dump vehicle. You can't sell what nobody will buy — exit liquidity is the rug. Chain-scout's rug heuristics flag exactly this shape (holder proxy + concentration bands + liquidity ratio).

> `chain-scout: RUGX demo token shows score 0.76 for this pattern`


## 2026-12-07 — Tip of the day: Market cap vs liquidity: the 10x rule

If a token's market cap is more than ~10x its DEX liquidity, even a successful small exit crashes the price — the classic soft-rug. A 20x+ ratio means the 'value' only exists on paper. Chain-scout computes mcap/liquidity per token when the data is available and scores the ratio into the token rug score.

> `chain-scout: rug flag reason text shows the exact ratio band`


## 2026-12-08 — Tip of the day: AI phishing is now fully automated — verify before you sign

LLMs generate perfect fake dapp frontends, support chats and wallet-connect popups in seconds. The rule is unchanged: never sign a blind signature, never approve max-uint from a link in a DM, and always confirm the domain of the site that opened the signing window. 'The AI said it's fine' is not a security control.

> `bookmark only: your wallet's phishing list + chain-scout for leftovers`


## 2026-12-09 — Tip of the day: Testnet-first: scan Sepolia before you touch mainnet

Every scanner feature can be exercised on Sepolia with faucet tokens and zero financial risk. Chain-scout defaults to Sepolia for live scans; mainnet requires MAINNET_ALLOWED=1. Demo habits on testnets, then apply the same discipline on mainnet.

> `MAINNET_ALLOWED=1 streamlit run app.py   # only when you mean it`


## 2026-12-10 — Tip of the day: Holder concentration is the single best on-chain rug predictor

Top-10 holder share of a token supply tells you who can dump at will. 90%+ concentration = the team wallet is the market. Keyless APIs rarely expose top-10 lists, so chain-scout uses a holders-count proxy when needed — and always labels which source it used, so you know the confidence of the signal.

> `chain-scout: concentration_signal() bands in heuristics.py`


## 2026-12-11 — Tip of the day: Dead tokens are free money for phishers

A token with no transfers in 30 days is 'dead' — yet it still shows a balance and a fake 'swap' button somewhere. Chain-scout scores dead tokens into rug exposure and dust exposure, because dead balances are precisely what phishing sites drain after a fresh approval.

> `chain-scout: dead_signal() window = 30 days`


## 2026-12-12 — Tip of the day: Your cost basis is not public — PnL tools must say so

Anyone claiming exact PnL from an address alone is guessing: cost basis lives off-chain (exchanges, wallets, tax records). Chain-scout only reports PnL where an entry price exists (demo wallets carry clearly-labeled demo entries); everything else is value-only. Treat 'AI PnL estimates' as entertainment, not tax advice.

> `chain-scout: estimate_pnl() skips tokens without basis`


## 2026-12-13 — Tip of the day: Whitelist your exchanges in the phishing scan

Inbound transfers from Binance/Coinbase hot wallets are normal activity; transfers from random EOA contracts are the airdrop-bait pattern. Chain-scout ships a small trusted-sender set (add your own via the fixture) and scores the share of unknown-sender inbound transfers in the last 30 days.

> `chain-scout: trust_senders in fixtures/demo_wallet.json`


## 2026-12-14 — Tip of the day: Decimals lie: check the token contract, not the label

A token with 6 decimals displays 1,000,000 units where one with 18 decimals shows 1,000,000,000,000,000,000 units of the same 'amount'. Scanners that ignore decimals produce fantasy valuations. Chain-scout always converts raw balances through the token's declared decimals before pricing.

> `chain-scout: TokenHolding.decimals drives all value math`


## 2026-12-15 — Tip of the day: Unlimited approval to a known router is still a risk

Infinite allowances to Uniswap/SushiSwap routers can't be drained by the router code today — but router upgrades, governance attacks and exploit chains make 'known and safe' a status that decays. Chain-scout downgrades router approvals to 'watch' and tells you to right-size them when convenient.

> `chain-scout: classify_approval() router branch -> 'watch'`


## 2026-12-16 — Tip of the day: Rainbow-phishing uses NFT approvals, not just ERC-20

setApprovalForAll is the ERC-721/1155 cousin of approve(): one signature and a marketplace contract can move every NFT you own. Chain-scout currently covers ERC-20; treat setApprovalForAll grants with the same paranoia and revoke them at the same cadence.

> `revoke.cash covers both token standards`


## 2026-12-17 — Tip of the day: A high risk score is a warning, not a verdict

Risk scores aggregate public-data signals and miss everything off-chain (who controls the deployer key, what the team is doing, regulatory status). Chain-scout's report always says so, and the score formula is printed inside the app — read it before you act on it.

> `chain-scout: 'How the score works' expander in app.py`


## 2026-12-18 — Tip of the day: Multichain wallets need per-chain scans

An approval on Ethereum says nothing about your Arbitrum or Polygon exposure: allowances are per-chain, per-token, per-spender. Chain-scout is Ethereum-first (Sepolia default) — add RPC endpoints for other chains and re-run the same heuristics per chain.

> `CHAIN_SCOUT_RPC_URL=https://… any chain's public RPC`


## 2026-12-19 — Tip of the day: Beware the 'verification' fake: verified code ≠ safe code

Scam tokens get their source verified on explorers too — verification only proves the deployed bytecode matches some source, not that the source is honest (hidden mint functions, blacklisted-router tax, owner-only transfers all verify fine). Don't let a green 'verified' checkmark replace your own flag checks.

> `chain-scout: treat holder/liquidity signals as primary, verified flag as noise`


## 2026-12-20 — Tip of the day: Keyless scanners are reproducible scanners

If a scanner needs your private API key, its results cannot be independently re-run — and 'trust me, I have the key' is exactly how scam tools operate. Chain-scout runs keyless (public RPC, free CoinGecko tier, bundled fixtures) so anyone can verify any report. Same logic applies to the tools you use.

> `python scripts/fetch_fixtures.py   # rebuilds the demo data`


## 2026-12-21 — Tip of the day: Fast-blockchain scams are faster — check time-to-rug

On chains with 2s blocks, a 'liquidity added, then removed within an hour' pattern is a rug you can watch in real time. For any token you buy on a fast chain, snapshot liquidity and top-10 holders when you enter, and diff them a week later. Chain-scout's fixture format makes such snapshots easy to persist.

> `chain-scout: run the scanner weekly, diff token_rug scores`


## 2026-12-22 — Tip of the day: The permission triage: revoke / reduce / keep

For every approval you find, pick a bucket: revoke now (EOA spender, known-bad, unlimited-on-unknown), reduce to a usable exact amount (routers you use monthly), keep only for actively-used core dapps. A monthly 10-minute triage removes 90% of wallet-drain surface.

> `chain-scout: Approvals tab verdicts sort straight into these buckets`


## 2026-12-23 — Tip of the day: Simulate before you sign — the free safety net

Tenderly Simulation, Fire (formerly Flashbots Protect), and wallet 'transaction preview' features execute a tx against a copy of chain state and show you the exact token deltas — before any gas is spent. Use them for anything an AI assistant suggested; simulations beat reading code for catching value-extraction tricks.

> `tenderly.co simulation of any approval/spend tx`


## 2026-12-24 — Tip of the day: Your scanner is only as good as its data freshness

Token prices, holder counts and approvals decay in hours. A report that says 'looks fine' from last week is a lie this week. Chain-scout stamps every snapshot with its timestamp and marks fixtures as static demo data — always check the stamp before trusting a cached report.

> `chain-scout: snapshot_ts in fixture meta + data_source label`


## 2026-12-25 — Tip of the day: Revoke unlimited allowances — the #1 wallet heist vector

Every `approve(token, spender, uint256.max)` you signed lets that spender drain the full token balance at any moment. Uniswap routers, bridges and 90% of dapps request them. Revoke anything you no longer use weekly (revoke.cash, etherscan token-approval checker, or a local script). Check your nonce-0 approval grants first — those never expire.

> `chain-scout: run app.py, open the Approvals tab, revoke every 'dangerous' row`


## 2026-12-26 — Tip of the day: An EOA spender with an allowance is a standing risk

Allowances should go to contracts, never to plain EOAs. A wallet that approved an EOA can have its balance pulled by a private key you don't control. Chain-scout flags any allowance whose spender has no code. If you ever see one in your own wallet, revoke it before you touch any other dapp.

> `python -c 'from chain_scout.heuristics import classify_approval; ...'`


## 2026-12-27 — Tip of the day: Airdrops are the bait, approvals are the hook

Dust and 'free' airdrops arrive from brand-new contracts precisely so you'll click: check the token page -> 'Approve to swap' -> sign a max-uint approval -> the airdrop contract or its 'migrate' frontend drains your real tokens. Treat any airdrop of a token you never bought as hostile until proven otherwise.

> `chain-scout: the Inbound tab labels unknown-sender transfers`


## 2026-12-28 — Tip of the day: Meme tokens with tiny holder counts are rug bait

A token with <2,500 holders, sub-$0.01 price and a top-10 concentration over 60% is statistically a pump-and-dump vehicle. You can't sell what nobody will buy — exit liquidity is the rug. Chain-scout's rug heuristics flag exactly this shape (holder proxy + concentration bands + liquidity ratio).

> `chain-scout: RUGX demo token shows score 0.76 for this pattern`


## 2026-12-29 — Tip of the day: Market cap vs liquidity: the 10x rule

If a token's market cap is more than ~10x its DEX liquidity, even a successful small exit crashes the price — the classic soft-rug. A 20x+ ratio means the 'value' only exists on paper. Chain-scout computes mcap/liquidity per token when the data is available and scores the ratio into the token rug score.

> `chain-scout: rug flag reason text shows the exact ratio band`


## 2026-12-30 — Tip of the day: AI phishing is now fully automated — verify before you sign

LLMs generate perfect fake dapp frontends, support chats and wallet-connect popups in seconds. The rule is unchanged: never sign a blind signature, never approve max-uint from a link in a DM, and always confirm the domain of the site that opened the signing window. 'The AI said it's fine' is not a security control.

> `bookmark only: your wallet's phishing list + chain-scout for leftovers`


## 2026-12-31 — Tip of the day: Testnet-first: scan Sepolia before you touch mainnet

Every scanner feature can be exercised on Sepolia with faucet tokens and zero financial risk. Chain-scout defaults to Sepolia for live scans; mainnet requires MAINNET_ALLOWED=1. Demo habits on testnets, then apply the same discipline on mainnet.

> `MAINNET_ALLOWED=1 streamlit run app.py   # only when you mean it`


## 2027-01-01 — Tip of the day: Holder concentration is the single best on-chain rug predictor

Top-10 holder share of a token supply tells you who can dump at will. 90%+ concentration = the team wallet is the market. Keyless APIs rarely expose top-10 lists, so chain-scout uses a holders-count proxy when needed — and always labels which source it used, so you know the confidence of the signal.

> `chain-scout: concentration_signal() bands in heuristics.py`


## 2027-01-02 — Tip of the day: Dead tokens are free money for phishers

A token with no transfers in 30 days is 'dead' — yet it still shows a balance and a fake 'swap' button somewhere. Chain-scout scores dead tokens into rug exposure and dust exposure, because dead balances are precisely what phishing sites drain after a fresh approval.

> `chain-scout: dead_signal() window = 30 days`

