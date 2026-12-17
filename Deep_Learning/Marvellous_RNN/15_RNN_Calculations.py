# ht = tanh(Wx * Xt + Wh * ht - 1 + b)

# Xt           Current inputs
# Wx           Weights of Current Inputs
# Wh           Weights of previous hiddbbhben state
# b            bias
# ht-1         previous hidden state
# tanh         Activation Function (-1 to 1)
# ht           New Hidden state

import numpy as np

def sigmoid(x):
    return 1 / (1+np.exp(-x))

def MarvellousRNNPredictions():
    print("Calculation of RNN")

    # Food was not good
    inputs = [1,2,5,3]

    hidden_states = 0

    # RNN parameters
    Wx = 0.5
    Wh = 0.8
    bias = 0.1

    # RNN calculations
    for time_step,x in enumerate(inputs):
        previous_hidden_states = hidden_states

        weighted_input = Wx * x
        weighted_memory = Wh * previous_hidden_states

        total = weighted_input + weighted_memory + bias

        hidden_states = np.tanh(total)

        print("Time Step :",time_step+1)
        print("Input :",x)
        print("Hidden State :",hidden_states)
        print("_"*30)

    # Step 2 : Final Hidden State
    print("Final Hidden State :",hidden_states)  

    # Step 3 : Output layer
    # Output = Wy * FinalHiddenState + output Bias

    Wy = 1.0
    output_bias = 0.0

    output = (Wy * hidden_states)+ output_bias

    print("Raw Output :",output)

def main():
    MarvellousRNNPredictions()

if __name__== "__main__":
    main()
