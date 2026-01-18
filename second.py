from first import Signal,LTI_System
import numpy as np
import matplotlib.pyplot as plt

def read_signal_from_file(filename):

    with open(filename, "r") as f:
        lines = f.readlines()
    nstart, nend = map(int, lines[0].split())
    values = list(map(float, lines[1].split()))
    
    INF = max(abs(nstart), abs(nend))
    signal = Signal(INF)
    for i, val in enumerate(values):
        n = nstart + i
        signal.set_value_at_time(n, val)
    return signal

if __name__ == "__main__":
    
    filename = "input_signal.txt" 
    input_signal = read_signal_from_file(filename)
    input_signal.plot("Noisy Input Signal")

    
    INF = input_signal.INF 
    impulse_response = Signal(INF)
    for n in range(-2, 3): 
        impulse_response.set_value_at_time(n, 1/5)
    impulse_response.plot("Impulse Response h(n) (5-point moving average)")

    system = LTI_System(impulse_response)
    output_signal = system.output(input_signal)

    output_signal.plot("Smoothed Output Signal")
