import math
import sys
class neuron:
    def __init__(self, function, outputs, bias, output_node):
        self.function = function
        self.outputs = outputs
        self.bias = bias
        self.output_node = output_node
    def calculate(self, inputs, output_node):
        function = self.function
        outputs = self.outputs
        total = 0
        for k, v in inputs.items():
            total += k*v
        if function == "step":
            if total >= self.bias:
                if self.output_node:
                    print("100")
                else:
                    self.send(100)
        elif function == "ReLU":
            if total <= 0:
                out = 0
            else:
                out = total
            if output_node:
                print(out)
            else:
                self.send(out)
        elif function == "sigmoid":
            out = 1/(1+math.exp(-total))
            if output_node:
                print(out)
            else:
                self.send(out)
        else:
            print("ERROR: no regognised function")
            print("the program will now quit")
            sys.exit()
    def send(self, info):
        for k, v in self.outputs.items():
            k.calculate({info: v})
def binary_input(msg):
    inp = int(input(msg))
    while input != 100 or 0:
        print("please enter 100 or 0")
        print("this program dose not yet support:")
        print("variable inputs")
        inp = input(msg)
    return inp
def demo():
    print("=================================")
    print("|  __    ___  ______  ___       |")
    print("|  | \   |  \ | ||  \ | |       |")
    print("|  |  \  |   \| ||   \| |       |")
    print("|  | | \ | |\   || |\   | |) \/ |")
    print("|  |_|\_\|_| \__||_| \__| |  |  |")
    print("|-------------------------------|")
    print("| ANN  ······················ 2 |")
    print("| User Guide ················ 3 |")
    print("| Cheat sheet ··············· 4 |")
    print("| Credits ··················· 5 |")
    print("|------------------------Page 2-|")
    print("| ANN                           |")
    print("| > ANN is a python package     |")
    print("| |- that is used to easily     |")
    print("| |- create and use Artificial  |")
    print("| |- Neuram Networks, or ANN    |")
    print("| |- for short (hence the name) |")
    print("| ANN is specialy created to be |")
    print("| simple and east-to-use so you |")
    print("| can understand ANNs and make  |")
    print("| your own without haveing the  |")
    print("| problem of wrighting the code |")
    print("| yourself. See below for the   |")
    print("| user guide.                   |")
    print("|------------------------Page 3-|")
    print("| User Guide                    |")
    print("| > To use ANN, all you need to |")
    print("| |- know is basic python and   |")
    print("| |- some special syntax.       |")
    print("| - Makeing a neuron            |")
    print("| An ANN consists of multiple   |")
    print("| neurons, and you need to      |")
    print("| define at least one to start. |")
    print("| To make a neuron, use the     |")
    print("| following code:               |")
    print("| ++python+++++++++++++++++++++ |")
    print("| |1 import ANN               | |")
    print("| |2 neuron = ANN.neuron(     | |")
    print("| |. function, output, bias,  | |")
    print("| |. output_node)             | |")
    print("| +++++++++++++++++++++++++++++ |")
    print("| where 'function' is the       |")
    print("| function the neuron uses,     |")
    print("| 'output' is a dictionary ({}) |")
    print("| 'bias' is the bias (or        |")
    print("| threshhold) and 'output_node' |")
    print("| is if it prints it's output   |")
    print("| (True for yes) or if it       |")
    print("| passes the output onto the    |")
    print("| next node (False).            |")
    print("| To calculate a run of the ANN |")
    print("| pass the calculate function   |")
    print("| with:                         |")
    print("| ++python+++++++++++++++++++++ |")
    print("| |1 neuron.calculate({input1:| |")
    print("| |. weight1, input2: weight2 | |")
    print("| |.//...}                    | |")
    print("| +++++++++++++++++++++++++++++ |")
    print("| note that you can pass as     |")
    print("| many arguments into the       |")
    print("| calculate function as you     |")
    print("| want, this is how you connect |")
    print("| the neurons.                  |")
    print("|------------------------Page 4-|")
    print("| Cheat Sheet                   |")
    print("| > This is a cheat sheet for   |")
    print("| |- everything ANN can do.     |")
    print("| Createing a neuron:           |")
    print("| ++python+++++++++++++++++++++ |")
    print("| |1 neuron = ANN.neuron(       |")
