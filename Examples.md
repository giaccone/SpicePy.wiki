# Learning by means of examples

## DC network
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
