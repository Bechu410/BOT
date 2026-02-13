import MetaTrader5 as mt5

SYMBOL = "XAUUSD"
TP_DISTANCE = 1.5          
DCA_DISTANCE = 1.5        
DCA_MULTIPLIERS = [
    1.3,
    1.7,
    2.1,
 
   
   
]
MAX_DCA = len(DCA_MULTIPLIERS)
HEDGE_SL = 0.3             
MAX_HEDGE = 5              
DEVIATION = 20             
MAX_SPREAD = 50            
LOOP_DELAY = 0.04           
MAX_ALLOWED_LOT = 0
MAX_TOTAL_POSITIONS = 20