import numpy as np

def ADOSCR(high, low, close):
    """
    Custom Accumulation/Distribution Oscillator:
    (H_t - C_{t-1}) / (H_t - L_t)
    
    high, low, close are pandas Series.
    """
    prev_close = close.shift(1)
    numerator = (high - prev_close)
    denominator = (high - low)
    result = numerator / denominator
    result = result.where(denominator != 0, np.nan)
    return result
