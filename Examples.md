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

## AC analysis

Let us consider the network in the following figure,

<p align="center">
<img src="./img/ac_circ.png" width="400">
</p>

the *AC analysis* provides the solution at sinusoidal steady-state. Please note that the generators $V_1$ and $I_5$ are provided as phasors. Furthermore, the lower-right insets specifies the frequency $f=50~\mathrm{Hz}$.

The circuit can be described by the file `network.net` including the following lines:

```
V1 1 0 10
R1 2 1 2 
R2 2 0 2 
C3 2 3 200e-6
R4 2 3 10
I5 3 2 2 90
L4 3 0 1e-3
.ac lin 1 50 50
```
**Please note** for generators with zero phase, the phase value in the netlist can be omitted (as it happens for $\underline{V}_1$ in this example).


The same code to solve the previous networks here provides on the terminal/shell the following result is obtained:

```bash
==============================================
               branch quantities              
==============================================
v(R1) = -5.3242+1.5889j V
i(R1) = -2.6621+0.7944j A
----------------------------------------------
v(R2) = 4.6758+1.5889j V
i(R2) = 2.3379+0.7944j A
----------------------------------------------
v(R4) = 4.1766+1.4870j V
i(R4) = 0.4177+0.1487j A
----------------------------------------------
v(L4) = 0.4992+0.1019j V
i(L4) = 0.3242-1.5889j A
----------------------------------------------
v(C3) = 4.1766+1.4870j V
i(C3) = -0.0934+0.2624j A
----------------------------------------------
v(V1) = 10.0000+0.0000j V
i(V1) = -2.6621+0.7944j A
----------------------------------------------
v(I5) = -4.1766-1.4870j V
i(I5) = 0.0000+2.0000j A
----------------------------------------------
```

Results can be obtained in polar notation using an optional input in the print command as shown below:

```python
prn.print_branch_quantity(net, polar=True)
```

This command provides the following result:

```bash
==============================================
               branch quantities              
==============================================
v(R1) =     5.5563 V <   163.3837°
i(R1) =     2.7781 A <   163.3837°
----------------------------------------------
v(R2) =     4.9384 V <    18.7683°
i(R2) =     2.4692 A <    18.7683°
----------------------------------------------
v(R4) =     4.4334 V <    19.5974°
i(R4) =     0.4433 A <    19.5974°
----------------------------------------------
v(L4) =     0.5094 V <    11.5336°
i(L4) =     1.6216 A <   -78.4664°
----------------------------------------------
v(C3) =     4.4334 V <    19.5974°
i(C3) =     0.2786 A <   109.5974°
----------------------------------------------
v(V1) =    10.0000 V <     0.0000°
i(V1) =     2.7781 A <   163.3837°
----------------------------------------------
v(I5) =     4.4334 V <  -160.4026°
i(I5) =     2.0000 A <    90.0000°
----------------------------------------------
```