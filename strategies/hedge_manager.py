import MetaTrader5 as mt5
from config import *
from order_manager import send_order, get_positions, get_price, close_position, close_all
from risk_manager import calculate_average_price
from logging_utils import log


def handle_hedge(state):

    if state.dca_count < MAX_DCA:
        return

    positions = get_positions()
    hedge_positions = [p for p in positions if p.type != state.direction]
    hedge_count_real = len(hedge_positions)

    # ================================
    # MAX HEDGE PROTECTION
    # ================================
    if hedge_count_real >= MAX_HEDGE:
        log("HEDGE", "Max hedge reached → CLOSE ALL")
        close_all()
        return

    # ================================
    # MANAGE EXISTING HEDGE (Virtual SL)
    # ================================
    if hedge_positions:

        hedge = hedge_positions[0]
        price = get_price(hedge.type)

    if hedge.type == mt5.ORDER_TYPE_BUY:
        sl_price = hedge.price_open - HEDGE_SL
        hit_sl = price <= sl_price
    else:
        sl_price = hedge.price_open + HEDGE_SL
        hit_sl = price >= sl_price

    if hit_sl:

        state.hedge_sl_count += 1
        log("HEDGE", f"Virtual SL HIT | Count={state.hedge_sl_count}")

        # nếu đạt max SL hedge → đóng toàn bộ
        if state.hedge_sl_count >= MAX_HEDGE:
            log("HEDGE", "Max hedge SL reached → CLOSE ALL")
            close_all()
            return

        state.last_hedge_entry = hedge.price_open
        close_position(hedge)
        state.waiting_reentry = True
        return

    return


    # ================================
    # DETERMINE HEDGE TYPE
    # ================================
    hedge_type = (
        mt5.ORDER_TYPE_SELL
        if state.direction == mt5.ORDER_TYPE_BUY
        else mt5.ORDER_TYPE_BUY
    )

    price = get_price(hedge_type)

    # ================================
    # RE-ENTRY HEDGE
    # ================================
    if state.waiting_reentry and state.last_hedge_entry is not None:

        if (
            (hedge_type == mt5.ORDER_TYPE_BUY and price >= state.last_hedge_entry)
            or
            (hedge_type == mt5.ORDER_TYPE_SELL and price <= state.last_hedge_entry)
        ):

            _, total_volume = calculate_average_price(state.direction)

            result = send_order(hedge_type, total_volume)

            if result:
                state.waiting_reentry = False
                log("HEDGE", f"Hedge RE-ENTRY OPENED | Price={result.price:.2f}")

        return

    # ================================
    # FIRST HEDGE
    # ================================
    if state.last_dca_price is None:
        return

    if state.direction == mt5.ORDER_TYPE_BUY:
        hedge_trigger = state.last_dca_price - DCA_DISTANCE
        condition = price <= hedge_trigger
    else:
        hedge_trigger = state.last_dca_price + DCA_DISTANCE
        condition = price >= hedge_trigger

    if not condition:
        return

    _, total_volume = calculate_average_price(state.direction)

    result = send_order(hedge_type, total_volume)

    if result:
        log("HEDGE", f"Hedge FIRST OPENED | Price={result.price:.2f}")




    

