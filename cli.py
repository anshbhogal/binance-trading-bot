import click
import json
import logging
from bot.logging_config import setup_logging
from bot.orders import OrderManager

# Setup logging first
logger = setup_logging()

@click.command()
@click.option('--symbol', required=True, help='Trading symbol (e.g., BTCUSDT)')
@click.option('--side', required=True, type=click.Choice(['BUY', 'SELL'], case_sensitive=False), help='Order side (BUY or SELL)')
@click.option('--type', 'order_type', required=True, type=click.Choice(['MARKET', 'LIMIT', 'STOP_MARKET'], case_sensitive=False), help='Order type (MARKET, LIMIT, or STOP_MARKET)')
@click.option('--quantity', required=True, type=float, help='Quantity to trade')
@click.option('--price', type=float, help='Price for LIMIT orders')
@click.option('--stop-price', type=float, help='Stop Price for STOP_MARKET orders')
def main(symbol, side, order_type, quantity, price, stop_price):
    """Simple Binance Futures Testnet Trading Bot CLI."""
    
    click.echo(f"Initializing order for {symbol}...")
    
    try:
        manager = OrderManager()
        result = manager.execute_order(symbol, side, order_type, quantity, price, stop_price)
        
        if result["success"]:
            click.secho("\n--- Order Placed Successfully ---", fg="green", bold=True)
            click.echo("Order Request Summary:")
            click.echo(json.dumps(result["request_summary"], indent=4))
            
            click.echo("\nOrder Response Details:")
            click.echo(json.dumps(result["response_details"], indent=4))
        else:
            click.secho(f"\n--- Order Failed ---", fg="red", bold=True)
            click.echo(f"Error: {result['error']}")
            
    except Exception as e:
        click.secho(f"\n--- Critical Error ---", fg="red", bold=True)
        click.echo(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
