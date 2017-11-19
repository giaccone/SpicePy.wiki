import numpy as np
import transient_sources as tsr
import matplotlib.pyplot as plt
plt.ion()

t = np.linspace(0, 100e-3, 10000)
v = tsr.pwl([[0,1],[10e-3,4],[40e-3, 4],[60e-3,0.5],[100e-3,0.5]],t=t)

h1 = plt.figure()
plt.plot(t*1e3, v, linewidth=2)
plt.xticks(np.arange(0,110,10),fontsize=18)
plt.yticks(fontsize=18)
plt.xlabel('time (ms)', fontsize=18)
plt.ylabel('voltage (V)', fontsize=18)
plt.grid()
plt.tight_layout()


i = tsr.pulse(1, 5, 10e-3, 5e-3, 10e-3, 10e-3, 35e-3,t=t)
h2 = plt.figure()
plt.plot(t*1e3, i, linewidth=2)
plt.xticks(np.arange(0,110,10),fontsize=18)
plt.yticks(fontsize=18)
plt.xlabel('time (ms)', fontsize=18)
plt.ylabel('current (A)', fontsize=18)
plt.grid()
plt.tight_layout()


v = tsr.sin(5, 4, 50, 5e-3, 35,30 ,t=t)
h3 = plt.figure()
plt.plot(t*1e3, v, linewidth=2)
plt.xticks(np.arange(0,110,10),fontsize=18)
plt.yticks(fontsize=18)
plt.xlabel('time (ms)', fontsize=18)
plt.ylabel('voltage (V)', fontsize=18)
plt.grid()
plt.tight_layout()

i = tsr.exp(-3, 4, 10e-3, 2e-3, 50e-3, 10e-3, t=t)
h4 = plt.figure()
plt.plot(t*1e3, i, linewidth=2)
plt.xticks(np.arange(0,110,10),fontsize=18)
plt.yticks(fontsize=18)
plt.xlabel('time (ms)', fontsize=18)
plt.ylabel('current (A)', fontsize=18)
plt.grid()
plt.tight_layout()