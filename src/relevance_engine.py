import math
from datetime import datetime

def temoporal_scre(event):
    month_diff = (datetime.now()-event.timestamp).days / 30
    return math.exp(-0.3 * month_diff)

def impact_score(event):
    return min(event.impact_value/10000, 1.0)

def relevance_score(event):
    t_score = temoporal_scre(event)
    i_score = impact_score(event)
    r_score = 1
    relevance =  0.4*t_score + 0.4*r_score + 0.2*i_score
    return relevance