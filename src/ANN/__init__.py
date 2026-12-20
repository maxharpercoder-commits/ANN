import math
import matplotlib.pyplot as plt
import threading
import time
import sys
class neuron:
    def __init__(self, function, outputs, bias, output_node, inp_len):
        self.function = function
        self.outputs = outputs
        self.bias = bias
        self.output_node = output_node
        self.inp_len = inp_len
    def calculate(self, input):
        nodeThread = threading.Thread(target=self.wait_then_calc, args = [input])
        nodeThread.start()
    def wait_then_calc(self, input):
        inputs = {}
        if len(inputs) < self.inp_len:
            for k,v in input.items():
                inputs[k] = v
        else:
            self.do_calc(inputs)
    def do_calc(self,inputs):
        function = self.function
        outputs = self.outputs
        output_node = self.output_node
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
                global ANNoutput
                ANNoutput = out
            else:
                self.send(out)
        else:
            print("ERROR: no regognised function")
            print("the program will now quit")
            sys.exit()
    def send(self, info):
        for k, v in self.outputs.items():
            k.calculate({info: v})
    def output():
        return str(self.ANNoutput)
class data_analysys:
    def __init__(self, data_dict_list):
        self.ddl = data_dict_list
    def TFscatterplot(self):
        fig, ax = plt.subplots()
        for item in range(2):
            scatters = self.ddl[item].items()
            for k,v in scatters:
                ax.scatter(k, v, color = self.color_true_false(str(item)), s=20)
    def color_true_false(item):
        if item == "0":
            return "green"
        elif item == "1":
            return "red"
class classifyer_8I1O4HL:
    def __init__(self, weights, biases):
        self.weights = weights
        self.biases = biases
        self.N1l1 = neuron("sigmoid", {self.N1l2: self.weights[0], self.N2l2: self.weights[1], self.N3l2: self.weights[2], self.N4l2: self.weights[3]}, self.biases[0], False, 8)
        self.N2l1 = neuron("sigmoid", {self.N1l2: self.weights[4], self.N2l2: self.weights[5], self.N3l2: self.weights[6], self.N4l2: self.weights[7]}, self.biases[1], False, 8)
        self.N3l1 = neuron("sigmoid", {self.N1l2: self.weights[8], self.N2l2: self.weights[9], self.N3l2: self.weights[10], self.N4l2: self.weights[11]}, self.biases[2], False, 8)
        self.N4l1 = neuron("sigmoid", {self.N1l2: self.weights[12], self.N2l2: self.weights[13], self.N3l2: self.weights[14], self.N4l2: self.weights[15]}, self.biases[3], False, 8)
        self.N5l1 = neuron("sigmoid", {self.N1l2: self.weights[16], self.N2l2: self.weights[17], self.N3l2: self.weights[18], self.N4l2: self.weights[19]}, self.biases[4], False, 8)
        self.N6l1 = neuron("sigmoid", {self.N1l2: self.weights[20], self.N2l2: self.weights[21], self.N3l2: self.weights[22], self.N4l2: self.weights[23]}, self.biases[5], False, 8)
        self.N1l2 = neuron("sigmoid", {self.N1l3: self.weights[24], self.N2l3: self.weights[25]}, self.biases[6], False, 6)
        self.N2l2 = neuron("sigmoid", {self.N1l3: self.weights[26], self.N2l3: self.weights[27]}, self.biases[7], False, 6)
        self.N3l2 = neuron("sigmoid", {self.N1l3: self.weights[28], self.N2l3: self.weights[29]}, self.biases[8], False, 6)
        self.N4l2 = neuron("sigmoid", {self.N1l3: self.weights[30], self.N2l3: self.weights[31]}, self.biases[9], False, 6)
        self.N1l3 = neuron("sigmoid", {self.N1l4: self.weights[32]}, self.biases[10], False, 4)
        self.N2l3 = neuron("sigmoid", {self.N1l4: self.weights[33]}, self.biases[11], False, 4)
        self.N1l4 = neuron("sigmoid", {}, self.biases[12], True, 2)
    def classify(self, data):
        for item in range(8):
            inp = data[item]
            self.N1l1.calculate(inp)
            self.N2l1.calculate(inp)
            self.N3l1.calculate(inp)
            self.N4l1.calculate(inp)
            self.N5l1.calculate(inp)
            self.N6l1.calculate(inp)
def binary_input(msg):
    inp = input(msg)
    while input != "100" or "0":
        print("please enter 100 or 0")
        print("this program dose not yet support:")
        print("variable inputs")
        inp = input(msg)
    return int(inp)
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
    print("| Classifyers ··············· 5 |")
    print("| Credits ··················· 6 |")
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
    print("| |1 neuron = ANN.neuron(     | |")
    print("| |. function, // \"sigmoid\"   | |")
    print("| |. output, // {neuron}      | |")
    print("| |. bias // 4                | |")
    print("| |. output_node) // True     | |")
    print("| +++++++++++++++++++++++++++++ |")
    print("| Doing a calculation:          |")
    print("| ++python+++++++++++++++++++++ |")
    print("| |1 node.calculate(          | |")
    print("| |. input // 3.4             | |")
    print("| +++++++++++++++++++++++++++++ |")
    print("|------------------------Page 5-|")
    print("| Classifyers                   |")
    print("| > Classifyers are pre-made    |")
    print("| |- ANNs, they have a special  |")
    print("| |- name -saying what it is:   |")
    print("| Nameing:                      |")
    print("| The classifyers' names have a |")
    print("| meaning: they are grouped     |")
    print("| into pairs of 2-3 charicters, |")
    print("| if it ends with an 'I', it is |")
    print("| how many inputs, 'O' for      |")
    print("| outputs. 'HL' is how many     |")
    print("| hidden layers it has (layers  |")
    print("| that are not inputs or        |")
    print("| outputs). e.g:                |")
    print("| 'classifyer_8I1O4HL' has 8    |")
    print("| inputs, 1 output, an 4 hidden |")
    print("| layers.                       |")
    print("|------------------------Page 6-|")
    print("| Credits                       |")
    print("| - Made with python            |")
    print("| - By Max Harper               |")
    print("| |- https://www.github.com/    |")
    print("| |- maxcoderharper-commits     |")
    print("=================================")
