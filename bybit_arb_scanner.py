import ccxt
import time
from itertools import permutations

# --- Configuration ---
TAKER_FEE = 0.0006  # 0.06% Bybit Taker Fee for Spot Trading
MIN_PROFIT_PERCENTAGE = 0.05  # Only show opportunities > 0.05% after fees

def fetch_and_calculate_opportunities():
    """Fetches market data and calculates all triangular arbitrage opportunities."""
    exchange = ccxt.okx({'enableRateLimit': True})
    
    try:
        markets = exchange.load_markets()
        spot_symbols = [s for s in markets if markets[s]['spot'] and markets[s]['active']]
        tickers = exchange.fetch_tickers(spot_symbols)
        
    except Exception as e:
        return f"Error connecting to Bybit or fetching data: {type(e).__name__} - {e}", []

    currencies = set()
    for symbol in spot_symbols:
        if '/' in symbol:
            base, quote = symbol.split('/')
            currencies.add(base)
            currencies.add(quote)

    arbitrage_opportunities = []

    for start_currency, intermediate_1, intermediate_2 in permutations(currencies, 3):
        
        symbol_1 = f"{intermediate_1}/{start_currency}"
        symbol_2 = f"{intermediate_2}/{intermediate_1}"
        symbol_3 = f"{start_currency}/{intermediate_2}"

        if not all(s in tickers for s in [symbol_1, symbol_2, symbol_3]):
            continue

        try:
            # Step 1: Buy Int1 with Start Currency (Taker Buy -> Use ASK)
            ask_1 = tickers[symbol_1]['ask']
            if not ask_1: continue
            amount_int1 = (1 / ask_1) * (1 - TAKER_FEE)

            # Step 2: Buy Int2 with Int1 (Taker Buy -> Use ASK)
            ask_2 = tickers[symbol_2]['ask']
            if not ask_2: continue
            amount_int2 = amount_int1 * (1 / ask_2) * (1 - TAKER_FEE)
            
            # Step 3: Sell Int2 for Start Currency (Taker Sell -> Use BID)
            bid_3 = tickers[symbol_3]['bid']
            if not bid_3: continue
            final_amount = amount_int2 * bid_3 * (1 - TAKER_FEE)

            net_profit_percentage = (final_amount - 1) * 100

            if net_profit_percentage > MIN_PROFIT_PERCENTAGE:
                path_description = f"{start_currency} -> {intermediate_1} -> {intermediate_2} -> {start_currency}"
                arbitrage_opportunities.append({
                    'profit_percent': net_profit_percentage,
                    'path': path_description,
                    'prices': f"{symbol_1} (Ask: {ask_1:.8f}), {symbol_2} (Ask: {ask_2:.8f}), {symbol_3} (Bid: {bid_3:.8f})"
                })
        
        except (TypeError, KeyError):
            continue

    arbitrage_opportunities.sort(key=lambda x: x['profit_percent'], reverse=True)
    return "", arbitrage_opportunities

def main():
    """Main loop to continuously scan and display opportunities."""
    
    print("🚀 Starting Bybit Triangular Arbitrage Scanner (Manual Mode) 🚀")
    print("---")
    print(f"Minimum Net Profit Threshold: {MIN_PROFIT_PERCENTAGE:.4f}%")
    print(f"Using Taker Fee of: {TAKER_FEE*100:.4f}% per leg.")
    print("---")
    
    while True:
        start_time = time.time()
        
        error, opportunities = fetch_and_calculate_opportunities()
        
        if error:
            print(f"\n[ERROR] {error}")
        elif opportunities:
            print(f"\n--- 🌟 BEST OPPORTUNITIES ({time.strftime('%H:%M:%S')}) 🌟 ---")
            
            for i, opp in enumerate(opportunities[:5]): 
                print(f"Rank {i+1}: **{opp['profit_percent']:.4f}%** | Path: {opp['path']}")
                print(f"       Details: {opp['prices']}")
                
            print(f"\nTotal profitable opportunities found: {len(opportunities)}")
        else:
            print(f"\n--- 🔎 No arbitrage found > {MIN_PROFIT_PERCENTAGE:.4f}% (Last Scan: {time.strftime('%H:%M:%S')}) ---")
            
        
        scan_time = time.time() - start_time
        print(f"Scan completed in {scan_time:.2f} seconds. Waiting...")
        
        time.sleep(max(0, 1.0 - scan_time))

if __name__ == "__main__":
    main()
