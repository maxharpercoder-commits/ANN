# ANN
> ANN is a python library that makes using Artificial Neural Networks (ANNs for short) very easy and simple

ANN is designed to be simple and easy to use, allowing you to understand how neural networks work and create your own without having to write all the complicated code yourself.

## Contents

- [About ANN](#about-ann)
- [Installation](#installation)
- [User Guide](#user-guide)
  - [Creating a Neuron](#creating-a-neuron)
  - [Calculating a Neuron](#calculating-a-neuron)
  - [Connecting Neurons](#connecting-neurons)
- [Cheat Sheet](#cheat-sheet)
- [Credits](#credits)

---

## About ANN

An Artificial Neural Network consists of multiple interconnected neurons. Each neuron processes inputs and produces an output.

ANN provides a simple way to create these neurons, configure their behaviour and connect them together to build neural networks.

## Installation
To install the ANN python library, run the following command in the terminal:
```bash
pip3 install --upgrade --force-reinstall git+https://github.com/maxharpercoder-commits/ANN.git
```
> The `--upgrade` and `--force-reinstall` make sure everything is clean and up-to-date.  
> Note: if you would like to be able to install it by `pip3 install ANN`, just say and I'll have a look at what I can do
## User Guide

To use ANN, you only need to know basic Python and a little bit of special syntax.

### Creating a Neuron

An Artificial Neural Network consists of multiple neurons. You need to define at least one neuron to get started.

First, import the ANN package:

```python
import ANN
```

To create a neuron, use:

```python
neuron = ANN.neuron(
    function,
    output,
    bias,
    output_node
)
```

The arguments are:

| Argument | Description |
|---|---|
| `function` | The function that the neuron uses to process its inputs. |
| `output` | A dictionary (`{}`) containing the neuron's output information. |
| `bias` | The neuron's bias (also known as its threshold). |
| `output_node` | Determines whether the neuron prints its output or passes it to another neuron. |

The `output_node` argument can be:

- `True`: Prints the output.
- `False`: Passes the output to the next neuron.

### Calculating a Neuron

To calculate the output of a neuron, use its `calculate()` function.

```python
neuron.calculate({
    input1: weight1,
    input2: weight2
})
```

Each input is paired with a corresponding weight.

You can provide as many inputs as you need.

### Connecting Neurons

You can connect multiple neurons by passing the output of one neuron into another.

This allows you to build larger neural networks, with each neuron processing information from the previous neurons.

Conceptually, a network might look like this:

```text
Input
  |
  v
Neuron 1
  |
  v
Neuron 2
  |
  v
Output
```

---

## Cheat Sheet

A quick reference to the main ANN features.

### Importing ANN

```python
import ANN
```

### Creating a Neuron

```python
neuron = ANN.neuron(
    function,
    output,
    bias,
    output_node
)
```

### Calculating a Neuron

```python
neuron.calculate({
    input1: weight1,
    input2: weight2
})
```

### Neuron Arguments

| Argument | Purpose |
|---|---|
| `function` | Processing function |
| `output` | Output dictionary |
| `bias` | Neuron bias or threshold |
| `output_node` | Whether to print or pass the output |

---

## Credits

**ANN - Artificial Neural Networks**

Created using Python.  
By [Max Harper](https://github.com/maxharpercoder-commits)
