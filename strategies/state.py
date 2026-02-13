class BotState:
    def __init__(self):
        self.entry_price = None
        self.entry_lot = None      
        self.direction = None

        self.dca_count = 0
        self.last_dca_price = None

        self.waiting_reentry = False
        self.last_hedge_entry = None

        self.hedge_sl_count = 0   # NEW
