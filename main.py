import time
from config import LOOP_DELAY
from mt5_connector import initialize, shutdown
from strategies.core_strategy import TradingStrategy

initialize()

bot = TradingStrategy()

print("Bot started. Waiting for manual trade...")

while True:
    bot.manage()
    time.sleep(LOOP_DELAY)
