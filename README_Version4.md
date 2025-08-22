# Solana Wallet PnL Tracker & Copy Trading Telegram Bot

## Features

- Track Solana wallet balances and (stub) calculate PnL
- Monitor host wallet for trades and copy to follower wallets (stubs for expansion)
- Stop loss and capital balancing (stubs)

## Setup

1. Clone the repository
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Set your Telegram bot token in `config.py`
4. Run bot:
   ```
   python bot.py
   ```

## Usage

- `/start`: Show welcome message
- `/status <wallet_address>`: Show wallet balances (PnL stub)
- `/set_host <address>`: (Stub) Set host wallet for trade copying

## Extending

- Fill in trade monitoring and copying logic in `trade_copier.py`
- Improve PnL calculation in `solana_utils.py`
- Add secure wallet management and more Telegram commands

## Error Checking

- Errors from Solana API will appear in the Telegram chat as JSON with an "error" field.
- Check your Telegram bot token and ensure you have internet access.
- For Solana mainnet, ensure the wallet address is valid and funded.
