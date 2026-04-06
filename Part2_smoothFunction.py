
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Apr  6 13:54:31 2026

@author: leolapfaffling
"""

#Fourier Reihen Skript für smooth function
    #periodische glatte funktion ohne sprünge:
    # f = lambda t: np.sin(t) + 0.5*np.cos(3*t)
# discrete

import numpy as np
import matplotlib.pyplot as plt

import os
script_name = os.path.basename(__file__)


#t is the independent variable
P = 2* np.pi #period value
BT= 0 #initian value of t (begin time)
ET=2* np.pi #final value of t (end time)
FS=1000 #number of discrete values of t between BT and ET

#the periodic real-valued function f(t) with period equal to P
#the periodic real-valued function f(t) with period equal to P
f = lambda t: np.sin(t) + 0.5*np.cos(3*t)
func_name = "f(t) = sin(t) + 0.5 cos(3t)"

#all discrete values of t in the interval from BT and ET
t_range = np.linspace(BT, ET, FS)
y_true = f(t_range) #the true f(t)

def compute_coeffs_discrete(f_vals, N):
    # Anzahl der Datenpunkte
    M = len(f_vals)

    # Leere Liste für (an, bn)
    result = []

    for n in range(N+1):
        # Summenformeln
        A_n = (2/M) * np.sum(f_vals * np.cos(2*np.pi*n*np.arange(M)/M))
        B_n = (2/M) * np.sum(f_vals * np.sin(2*np.pi*n*np.arange(M)/M))

        result.append((A_n, B_n))

    return np.array(result)

#function that computes the real form Fourier series using an and bn coefficients
def fit_func_by_fourier_series_with_real_coeffs(t, AB):
    result = 0.
    A = AB[:,0]
    B = AB[:,1]
    for n in range(0, len(AB)):
        if n > 0:
            result +=  A[n] * np.cos(2. * np.pi * n * t / P) + B[n] * np.sin(2. * np.pi * n * t / P)
        else:
            result +=  A[0]/2.
    return result

maxN=6
COLs = 2 #cols of plt
ROWs = 1 + (maxN-1) // COLs #rows of plt
plt.rcParams['font.size'] = 8
fig, axs = plt.subplots(ROWs, COLs)
fig.tight_layout(rect=[0, 0, 1, 0.95], pad=3.0)
#fig.suptitle(func_name + "   with period P=" + str(P))
fig.suptitle(func_name + f"   with period P={P:.3e}")


#plot, in the range from BT to ET, the true f(t) in blue and the approximation in red
for N in range(1, maxN + 1):
    #AB contains the list of couples of (an, bn) coefficients for n in 1..N interval.
    f_vals = f(t_range)
    #f_vals = f(t_range) + 0.1*np.random.randn(len(t_range))
    AB_disc = compute_coeffs_discrete(f_vals, N)
    y_approx_disc = fit_func_by_fourier_series_with_real_coeffs(t_range, AB_disc)

   
    #y_approx contains the discrete values of approximation obtained by the Fourier series
    y_approx_disc = fit_func_by_fourier_series_with_real_coeffs(t_range, AB_disc)
    
    row = (N-1) // COLs
    col = (N-1) % COLs
    axs[row, col].set_title('case N=' + str(N))
    #axs[row, col].plot(t_range, y_true, color="blue", label="Original")
    #axs[row, col].plot(t_range, y_approx_trap, color="red", label="Fourier approx")
    #axs[row, col].legend()
    if N == 1:
        axs[row, col].plot(t_range, y_true, color="blue", label="Original")
        axs[row, col].plot(t_range, y_approx_disc, color="red", label="Fourier approx")
    else:
        axs[row, col].plot(t_range, y_true, color="blue")
        axs[row, col].plot(t_range, y_approx_disc, color="red")
    

error_simp = np.sqrt(np.mean((y_true - y_approx_disc)**2))
error_str = f"{error_simp:.3e}"

#fig.suptitle(script_name + " – " + func_name + f" (P={P})")
fig.legend(
    loc="lower center",
    ncol=2,
    bbox_to_anchor=(0.5, -0.02)
)
fig.text(0.5, -0.10, f"Convergence disc: {error_str}", 
         ha="center", fontsize=10)

 
plt.show()



