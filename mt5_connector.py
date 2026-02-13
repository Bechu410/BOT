import MetaTrader5 as mt5
from config import SYMBOL

def initialize():
    if not mt5.initialize():
        raise Exception("MT5 initialize failed")

    mt5.symbol_select(SYMBOL, True)

def shutdown():
    mt5.shutdown()

def get_tick():
    return mt5.symbol_info_tick(SYMBOL)
