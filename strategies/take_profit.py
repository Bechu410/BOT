import MetaTrader5 as mt5
from config import TP_DISTANCE
from order_manager import get_price, get_positions, modify_tp
from risk_manager import calculate_average_price
from logging_utils import log


def update_total_tp(state):

    avg_price, _ = calculate_average_price(state.direction)
    if avg_price is None:
        return

    if state.direction == mt5.ORDER_TYPE_BUY:
        tp_price = avg_price + TP_DISTANCE
    else:
        tp_price = avg_price - TP_DISTANCE

    positions = get_positions()

    for p in positions:
        modify_tp(p, tp_price)

    log("TP", f"Updated total TP → {tp_price:.2f}")
