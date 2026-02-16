import numpy as np
import matplotlib.pyplot as plt

data = np.genfromtxt("Z:\Homework\Homework 1\inner_edge_Fig6.325", skip_header=3, invalid_raise=False, filling_values=np.nan)
data = data[~np.isnan(data).all(axis=1)]

surface_temp = data[:, 0]
S_eff = data[:, 1]
albedo = data[:, 2]
FH2O = data[:, 3]
FTIR1 = data[:, 4]
FTSO = data[:, 5]

albedo_list = np.array_split(albedo, len(albedo)//27)
surface_temp_list = np.array_split(surface_temp, len(surface_temp)//27)
t_eff = np.arange(2600, 7201, 200)

#print(albedo_list[6], surface_temp_list[6])

plt.figure()
plt.plot(surface_temp_list[0], albedo_list[0])
plt.plot(surface_temp_list[6], albedo_list[6])
plt.plot(surface_temp_list[11], albedo_list[11])
plt.plot(surface_temp_list[16], albedo_list[16])
plt.plot(surface_temp_list[23], albedo_list[23])
plt.title("Surface Temperature vs Planetary Albedo")
plt.xlabel("Surface Temperature (K)")
plt.ylabel("Planetary Albedo")
plt.xlim(200, 2000)
plt.ylim(0, 0.4)
plt.xticks(np.arange(200, 2001, 200))
plt.yticks(np.arange(0, 0.41, 0.05))
plt.annotate(r"$T_\mathrm{eff}\,=\,2600\;K$", xy = (1500, 0.05))
plt.arrow(1475, 0.04, -175, -0.03, head_width=0.008, head_length=30, fc='black', ec='black')
plt.annotate(r"$T_\mathrm{eff}\,=\,3800\;K$", xy = (880, 0.055))
plt.arrow(850, 0.055, -100, -0.013, head_width=0.008, head_length=30, fc='black', ec='black')
plt.annotate(r"$T_\mathrm{eff}\,=\,4800\;K$", xy = (880, 0.11))
plt.arrow(850, 0.11, -100, -0.013, head_width=0.008, head_length=30, fc='black', ec='black')
plt.annotate(r"$T_\mathrm{eff}\,=\,5800\;K$", xy = (880, 0.2))
plt.arrow(850, 0.2, -100, -0.013, head_width=0.008, head_length=30, fc='black', ec='black')
plt.annotate(r"$T_\mathrm{eff}\,=\,7200\;K$", xy = (880, 0.32))
plt.arrow(850, 0.32, -100, -0.013, head_width=0.008, head_length=30, fc='black', ec='black')

S_eff_list = np.array_split(S_eff, len(S_eff)//27)

plt.figure()
plt.plot(surface_temp_list[0], S_eff_list[0], label=r"$T_\mathrm{eff}\,=\,2600\;K$")
plt.plot(surface_temp_list[6], S_eff_list[6], label=r"$T_\mathrm{eff}\,=\,3800\;K$")
plt.plot(surface_temp_list[11], S_eff_list[11], label=r"$T_\mathrm{eff}\,=\,4800\;K$")
plt.plot(surface_temp_list[16], S_eff_list[16], label=r"$T_\mathrm{eff}\,=\,5800\;K$")
plt.plot(surface_temp_list[23], S_eff_list[23], label=r"$T_\mathrm{eff}\,=\,7200\;K$")
plt.title("Surface Temperature vs Effective Stellar Flux")
plt.xlabel("Surface Temperature (K)")
plt.ylabel(r"$S_\mathrm{eff}$")
plt.xlim(200, 2000)
plt.ylim(0, 1.6)
plt.xticks(np.arange(200, 2001, 200))
plt.yticks(np.arange(0, 1.61, 0.2))
plt.legend()
plt.show()