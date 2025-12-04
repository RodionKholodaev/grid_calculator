from src.calculator.schemas import GridInput, GridOutput
# TODO: нужно обработать деление на ноль
# TODO: нужно обработать процент больше 100
def calculate_grid_strategy(data: GridOutput) -> GridOutput:
    # все подсчитано для long
    # считает когда меня ликвидирует (при какой цене и на сколько должна опуститься цена)

    current_price = data.current_price
    deposit = data.deposit
    grid_count = data.grid_count
    grid_overlap_percent = data.grid_overlap_percent
    gap = data.gap
    martingale = data.martingale
    leverage = data.leverage

    first_order_deposit = deposit / (((1+martingale/100)**grid_count -1)*(100/martingale))
    orders_val = [first_order_deposit * (1 + martingale/100)**i for i in range(grid_count)]
    orders_percent = [gap + i * grid_overlap_percent/(grid_count -1) for i in range(grid_count)]


    deposit_x_percent = sum([dep*per for dep, per in zip(orders_val, orders_percent)])
    twotimes_los_percent = 200/leverage+ deposit_x_percent/deposit
    liq_percent = twotimes_los_percent
    liq_price = current_price * (1 - liq_percent/100)

    return GridOutput(
        liq_price=round(liq_price,6),
        liq_percent=round(liq_percent,2)
    )


