import numpy as np
import matplotlib.pyplot as plt

class Signal:
    def __init__(self, INF):
        self.INF = INF
        self.length = 2 * INF + 1
        self.offset = INF
        self.data = np.zeros(self.length)

    def set_value_at_time(self, t, value):
        # Set the value at time index t
        i = self.offset + t
        if 0<= i < self.length:
            self.data[i] = value
        else:
            print(f"Index {t} is invalid for INF = {self.INF}")

    def shift(self, k):
        # Shift the signal and return the resultant signal
        result = Signal(self.INF)
        for n in range(-self.INF, self.INF+1):
            temp = self.data[n + self.offset]
            i = n + k + self.offset
            if 0 <= i < self.length:
                result.data[i] = temp
        return result

    def add(self, other):
        # Add two signals and return the resultant signal
        sum = Signal(self.INF)
        sum.data = self.data + other.data
        return sum

    def multiply(self, scalar):
        # Multiply a constant value with the signal
        product = Signal(self.INF)
        product.data = self.data * scalar
        return product

    def plot(self, title="Discrete Signal"):
        # Plot the signal
        n_axis = np.arange(-self.INF, self.INF+1)
        plt.stem(n_axis, self.data)
        plt.title(title)
        plt.xlabel("n")
        plt.ylabel("Amplitude")
        plt.show()

class LTI_System:
    def __init__(self, impulse_response: Signal):
        # Initialize
        self.impulse_response = impulse_response

    def linear_combination_of_impulses(self, input_signal: Signal):
        # Decompose the signal into impulses and corresponding coefficients
        result = []
        for n in range(-input_signal.INF,input_signal.INF + 1):
            value = input_signal.data[n + input_signal.offset] # scaling value
            if value != 0:
                delta = Signal(input_signal.INF)
                delta.set_value_at_time(n,1) # shifted impulse
                result.append((value,delta))
        return result

    def output(self, input_signal: Signal):
        # Calculate and return the output signal
        output_signal = Signal(input_signal.INF)
        impulses = self.linear_combination_of_impulses(input_signal)

        for value,delta in impulses:
            t = np.argmax(delta.data) - delta.offset # index 
            shifted_impulse_response = self.impulse_response.shift(t)
            output_signal = output_signal.add(shifted_impulse_response.multiply(value))
        
        return output_signal

if __name__ == "__main__":
    INF = 10

    # Input signal x(n)
    x = Signal(INF)
    x.set_value_at_time(-2, 1)
    x.set_value_at_time(0, 2)
    x.set_value_at_time(3, -1)

    x.plot("Input Signal x(n)")

    # Impulse response h(n)
    h = Signal(INF)
    h.set_value_at_time(0, 1)
    h.set_value_at_time(1, 0.5)

    h.plot("Impulse Response h(n)")

    # LTI System
    system = LTI_System(h)

    # Output
    y = system.output(x)
    y.plot("Output Signal y(n)")

