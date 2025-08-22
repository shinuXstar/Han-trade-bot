from solana.rpc.api import Client

def get_wallet_balances(wallet_address):
    try:
        client = Client("https://api.mainnet-beta.solana.com")
        resp = client.get_token_accounts_by_owner(wallet_address, {"programId": "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"})
        balances = []
        for acc in resp['result']['value']:
            amount = acc['account']['data']['parsed']['info']['tokenAmount']['uiAmount']
            mint = acc['account']['data']['parsed']['info']['mint']
            balances.append({'mint': mint, 'amount': amount})
        return balances
    except Exception as e:
        return {"error": str(e)}

def get_transaction_history(wallet_address, limit=100):
    try:
        client = Client("https://api.mainnet-beta.solana.com")
        resp = client.get_signatures_for_address(wallet_address, limit=limit)
        return resp['result']
    except Exception as e:
        return {"error": str(e)}

def calculate_pnl(wallet_address):
    try:
        balances = get_wallet_balances(wallet_address)
        # TODO: fetch transaction history and compute PnL
        return balances
    except Exception as e:
        return {"error": str(e)}