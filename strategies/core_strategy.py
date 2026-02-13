import MetaTrader5 as mt5
from order_manager import get_positions
from strategies.state import BotState
from strategies.take_profit import update_total_tp
from strategies.dca_manager import handle_dca
from strategies.hedge_manager import handle_hedge
from logging_utils import log


class TradingStrategy:

    def __init__(self):
        self.state = BotState()

    def detect_manual_trade(self):

        positions = get_positions()

        if not positions:
            return

        for p in positions:
            if p.magic == 0:
                self.state.entry_price = p.price_open
                self.state.entry_lot = p.volume 
                self.state.direction = p.type

                log("ATTACH",
                    f"Manual {'BUY' if p.type == 0 else 'SELL'} detected | Entry={p.price_open}")

                update_total_tp(self.state)
                return

    def manage(self):

        if self.state.entry_price is None:
            self.detect_manual_trade()
            return

        positions = get_positions()

        if not positions:
            log("RESET", "All positions closed. Waiting new manual trade.")
            self.state = BotState()
            return

        handle_dca(self.state)
        handle_hedge(self.state)
