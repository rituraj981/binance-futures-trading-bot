# trading_bot/cli.py
import click
from bot.orders import OrderManager
from bot.validators import validate_order_inputs


@click.command()
@click.option("--symbol", required=True, prompt=True)
@click.option("--side", type=click.Choice(["BUY", "SELL"], case_sensitive=False), required=True, prompt=True)
@click.option("--type", "order_type", type=click.Choice(["MARKET", "LIMIT"], case_sensitive=False), required=True, prompt=True)
@click.option("--qty", type=float, required=True, prompt="Quantity")
@click.option("--price", type=float, required=False)
def main(symbol, side, order_type, qty, price):
    """Binance Futures Testnet Trading Bot CLI"""

    try:
        validate_order_inputs(symbol, side, order_type, qty, price)

        manager = OrderManager()
        response = manager.place_order(symbol, side, order_type, qty, price)

        click.secho("\n" + "=" * 45, fg="green", bold=True)
        click.secho(" ORDER PLACED SUCCESSFULLY ", fg="green", bold=True)
        click.secho("=" * 45, fg="green", bold=True)

        click.echo(f"🔹 Symbol:       {response.get('symbol')}")
        click.echo(f"🔹 Order ID:     {response.get('orderId')}")
        click.echo(f"🔹 Order Type:   {response.get('type')}")
        click.echo(f"🔹 Side:         {response.get('side')}")
        click.echo(f"🔹 Executed Qty: {response.get('executedQty')}")
        click.echo(f"🔹 Avg Price:    {response.get('avgPrice', 'N/A')}")
        click.echo(f"🔹 Status:       {response.get('status')}")

        click.secho("=" * 45 + "\n", fg="green", bold=True)

    except ValueError as ve:
        click.secho(f"\n VALIDATION ERROR: {ve}\n", fg="red", bold=True)

    except Exception as e:
        click.secho(f"\n FATAL ERROR: {e}\n", fg="red", bold=True)


if __name__ == "__main__":
    main(standalone_mode=False)