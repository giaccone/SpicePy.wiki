# Learning by means of examples

## DC network
Let us consider the network in the following figure,

<p align="center">
<img src="./img/dc_circ.png" width="350">
</p>

it is described by the file `network.net` including the following lines:

```
R2 1 2 5 
R1 1 3 10
V2 2 0 15
V1 3 0 5 
I1 2 1 2 
R3 1 0 2 
.op
```

**Please note** that elements are intentionally included without a fixed order because it not required any specific sequence.

The network can be solved executing the following python code:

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

```bash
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


**Please note** that the output is reordered: resistors, voltage sources and then current sources (independently of the element order in the file `network.net`).


## Operating point analysis

Let us consider the network in the following figure,

<p align="center">
<img src="./img/op_circ.png" width="400">
</p>

the *operating point analysis* provides the solution at steady-state. Since the generators $V_1$ and $I_5$ are time independent (i.e. constant), SpicePy solves the circuit considering:

* inductors as short-circuits
* capacitors as open-circuits

The circuit can be described by the file `network.net` including the following lines:

```
V1 1 0 10
R1 2 1 2 
R2 2 0 2 
C3 2 3 200e-6
R4 2 3 10
I5 3 2 2
L4 3 0 1e-3
.op
```

The same code to solve the DC network here provides on the terminal/shell the following result is obtained:

```bash
==============================================
               branch quantities              
==============================================
v(R1) =    -3.6364 V
i(R1) =    -1.8182 A
----------------------------------------------
v(R2) =     6.3636 V
i(R2) =     3.1818 A
----------------------------------------------
v(R4) =     6.3636 V
i(R4) =     0.6364 A
----------------------------------------------
v(L4) =     0.0000 V
i(L4) =    -1.3636 A
----------------------------------------------
v(C3) =     6.3636 V
i(C3) =     0.0000 A
----------------------------------------------
v(V1) =    10.0000 V
i(V1) =    -1.8182 A
----------------------------------------------
v(I5) =    -6.3636 V
i(I5) =     2.0000 A
----------------------------------------------
```

As a side note, one can verify the principle of power conservation multiplying the branch voltages (`net.vb`) with the branch currents (`net.ib`) in this way:

```python
>>> power_sum = np.sum(net.vb * net.ib)
>>> print(power_sum)
0.0
```

**Please note** that in SpicePy all two-terminals are analyzed using *passive sign convention*.