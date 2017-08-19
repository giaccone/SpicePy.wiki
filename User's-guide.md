# Introduction

The SpicePy wiki provides the minimum information to use the code.

# Netlist
SpicePy makes use of a *netlist* to describe the circuit. The notation used is very similar to the SPICE one. A netlist is a text file (common extensions are *.net* or *.cir*).

## Components
In a netlist every component is defined as:

```
<label><X>  <node+>  <node->  <value>  <other optional information>
```

where:

* `<label><X>` is the `label` of the component and `X` is an identification number
* `<node+>` is one node to which the component is connected. The sign `+` indicates that it is conventionally the positive node
* `<node->` is one node to which the component is connected. The sign `-` indicates that it is conventionally the negative node
* `<value>` is the value of the component
* `<other optional information>` can be, for example, initial conditions for dynamic components of the phase of a generator to be used in AC problems

To give an example, a 5.6 ohm resistor caller `R3` connected between nodes 1 and 5 is described in the netlist by:

```
R3  1  5  5.6
```

## Analysis
The analysis is defined using standard SPICE simulation commands. The simulation command have to be included at the end (last line) of the netlist.
Right now SpicePy supports only two kind of simulation:

* *Operating point analysis*: used to solve direct current (DC) networks and also to compute the initial conditions of circuits including dynamic componets
* *AC analysis*: used to solve AC network in frequency domanin

### Operating point analysis
To perform an operating point analysis it is sufficient to add at the end of the netlist the following simulation command:

```
.op
```

### AC analysis
The AC analysis is defined by the following simulation command:

```
.ac  type  n  f1  f2
```

where:

* `.ac` indicated the AC analysis
* `type` indicates how to create the frequency range. It can be:
	* `lin` for a linear sweep with `n` points between frequencies `f1` and `f2 (> f1)`
	* `dec` for a logarithmic sweep (by decades) with `n` points between frequencies `f1` and `f2 (> f1)`
	* `oct` for a logarithmic sweep (by octaves) with `n` points between frequencies `f1` and `f2 (> f1)`

**Right now** SpicePy only supports a single frequency simulation using the following notation:

```
.ac  lin  1  f  f
```

# Learning by means of examples

## A DC network
Let us consider the network in the following figure,

<p align="center">
<img src="./img/circ.png" width="350">
</p>

it is described by the file *network.net* including the following lines:

```
R2 1 2 5 
R1 1 3 10
V2 2 0 15
V1 3 0 5 
I1 2 1 2 
R3 1 0 2 
.op
```
<p align="center">
(Elements are intentionally included without a fixed order.)
</p>

The network can be solved executing the following python script:

```python
# import SciPy modules
import netlist as ntl
from netsolve import net_solve
import netprint as prn 

# read netlist
net = ntl.Network('network.net')

# compute the circuit solution
net_solve(net)

# compute branch quantities
net.branch_voltage()
net.branch_current()

# print results
prn.print_branch_quantity(net)
```

On the terminal/shell the following result is obtained:

```
==============================================
               branch quantities              
==============================================
v(R1) =     1.8750 V
i(R1) =     0.1875 A
----------------------------------------------
v(R2) =    -8.1250 V
i(R2) =    -1.6250 A
----------------------------------------------
v(R3) =     6.8750 V
i(R3) =     3.4375 A
----------------------------------------------
v(V1) =     5.0000 V
i(V1) =     0.1875 A
----------------------------------------------
v(V2) =    15.0000 V
i(V2) =    -3.6250 A
----------------------------------------------
v(I1) =     8.1250 V
i(I1) =     2.0000 A
----------------------------------------------
```

<p align="center">
(Please note that the output is reordered: resistors, voltage sources and then current sources.)
</p>

## To be continued (work in progress...)
