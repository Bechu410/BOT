import MetaTrader5 as mt5
from config import DCA_DISTANCE, MAX_DCA, DCA_MULTIPLIERS
from order_manager import send_order, get_price
from strategies.take_profit import update_total_tp
from logging_utils import log


def handle_dca(state):
    if state.hedge_count > 0:
        return

    if state.dca_count >= MAX_DCA:
        return

    price = get_price(state.direction)

    base_lot = state.entry_lot

    # ===== XÁC ĐỊNH MỐC GIÁ THAM CHIẾU =====
    if state.dca_count == 0:
        reference_price = state.entry_price
    else:
        reference_price = state.last_dca_price

    # ===== TÍNH TRIGGER THEO GRID =====
    if state.direction == mt5.ORDER_TYPE_BUY:
        trigger_price = reference_price - DCA_DISTANCE
        condition = price <= trigger_price
    else:
        trigger_price = reference_price + DCA_DISTANCE
        condition = price >= trigger_price

    if not condition:
        return

    # ===== TÍNH LOT THEO MULTIPLIER =====
    multiplier = DCA_MULTIPLIERS[state.dca_count]
    new_lot = round(base_lot * multiplier, 2)

    result = send_order(state.direction, new_lot)

    if result:
        state.dca_count += 1
        state.last_dca_price = result.price   # cập nhật mốc mới
        update_total_tp(state)

        direction_str = "BUY" if state.direction == mt5.ORDER_TYPE_BUY else "SELL"

        log("DCA",
            f"DCA {state.dca_count} OPENED | "
            f"Lot={new_lot} | Price={result.price:.2f}")
