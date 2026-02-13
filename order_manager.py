import MetaTrader5 as mt5
from config import *
from mt5_connector import get_tick

def get_price(order_type):
    tick = get_tick()
    return tick.ask if order_type == mt5.ORDER_TYPE_BUY else tick.bid


def send_order(order_type, lot):

    price = get_price(order_type)

    filling_types = [
        mt5.ORDER_FILLING_RETURN,
        mt5.ORDER_FILLING_IOC,
        mt5.ORDER_FILLING_FOK
    ]

    for filling in filling_types:

        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": SYMBOL,
            "volume": lot,
            "type": order_type,
            "price": price,
            "deviation": DEVIATION,
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": filling,
        }

        result = mt5.order_send(request)

        if result and result.retcode == mt5.TRADE_RETCODE_DONE:
            return result

    return None


def get_positions():
    return mt5.positions_get(symbol=SYMBOL)


def close_position(position):

    opposite = mt5.ORDER_TYPE_SELL if position.type == mt5.ORDER_TYPE_BUY else mt5.ORDER_TYPE_BUY

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": SYMBOL,
        "volume": position.volume,
        "type": opposite,
        "position": position.ticket,
        "price": get_price(opposite),
        "deviation": DEVIATION,
    }

    mt5.order_send(request)


def close_all():
    positions = get_positions()
    if positions:
        for p in positions:
            close_position(p)


def modify_tp(position, tp_price):

    request = {
        "action": mt5.TRADE_ACTION_SLTP,
        "position": position.ticket,
        "symbol": SYMBOL,
        "tp": tp_price,
        "sl": 0.0,
    }

    mt5.order_send(request)
