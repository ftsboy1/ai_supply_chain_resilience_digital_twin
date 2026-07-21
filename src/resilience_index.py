def resilience_score(history):
    risk=history[-1]['risk']
    cap=history[-1]['capacity']
    return max(0,min(100,(1-risk)*70+cap*30))
