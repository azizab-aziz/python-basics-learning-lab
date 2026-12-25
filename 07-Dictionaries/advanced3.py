#%%

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

inventory = {
    "LAP-001": {"name": "Laptop", "quantity": 5, "price": 2500.0},
    "MON-001": {"name": "Monitor", "quantity": 12, "price": 650.0},
    "KBD-001": {"name": "Keyboard", "quantity": 25, "price": 120.0},
    "SCN-001": {"name": "Barcode", "quantity": 0, "price": 340.0},
    "MSE-001": {"name": "Mouse", "quantity": 8, "price": 45.0},
    "PRT-001": {"name": "Printer", "quantity": 3, "price": 480.0},
}

reorder_level = 10

def show_inventory():
    table = Table(title="INVENTORY BY SKU", border_style="cyan")

    table.add_column("SKU", style="bold cyan")
    table.add_column("Product", style="white")
    table.add_column("Qty", justify="right")
    table.add_column("Status", justify="center")
    table.add_column("Total Value", justify="right", style="green")

    total_value = 0.0
    for sku, item in inventory.items():
        value = item["quantity"] * item["price"]
        total_value += value

        # Color-code stock status automatically
        if item["quantity"] == 0:
            status = "[bold red]OUT OF STOCK[/]"
        elif item["quantity"] <= reorder_level:
            status = "[yellow]LOW STOCK[/]"
        else:
            status = "[green]IN STOCK[/]"

        table.add_row(
            sku,
            item["name"],
            str(item["quantity"]),
            status,
            f"{value:,.2f} TND"
        )

    console.print(table)
    console.print(Panel(f"[bold]Total Products:[/] {len(inventory)}  |  [bold green]Total Value:[/] {total_value:,.2f} TND"))

# Run it in the regular VS Code terminal (Play button ▷)
show_inventory()

show_inventory()

while True:
    sku = input("SKU to receive stock (or done): ").strip().upper()
    if sku == "DONE":
        break

    if sku not in inventory:
        console.print(f"[bold red]{sku} is not in the inventory.[/]")
        continue

    qty = int(input(f"Quantity to add for {inventory[sku]['name']}: "))
    inventory[sku]["quantity"] += qty

    console.print(f"\n[bold green]Updated {sku}![/]")
    show_inventory()


# %%
