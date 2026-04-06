#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Apr  2 13:06:26 2026

@author: leolapfaffling
"""
# scipy.integrate "automatisierte Blackbox"
#JETZT geändert damit es eine periodische glatte funktion ohne sprünge wird:
    # f = lambda t: np.sin(t) + 0.5*np.cos(3*t)

import numpy as np
import scipy.integrate as spi
import matplotlib.pyplot as plt

#t is the independent variable
P = 2* np.pi #period value
BT= 0 #initian value of t (begin time)
ET=2* np.pi #final value of t (end time)
FS=1000 #number of discrete values of t between BT and ET

#the periodic real-valued function f(t) with period equal to P
f = lambda t: np.sin(t) + 0.5*np.cos(3*t)
func_name = "f(t) = sin(t) + 0.5 cos(3t)"

#all discrete values of t in the interval from BT and ET
t_range = np.linspace(BT, ET, FS)
y_true = f(t_range) #the true f(t)

#function that computes the real fourier couples of coefficients (a0, 0), (a1, b1)...(aN, bN)
def compute_real_fourier_coeffs(func, N):
    result = []
    for n in range(N+1):
        an = (2./P) * spi.quad(lambda t: func(t) * np.cos(2 * np.pi * n * t / P), 0, P)[0]
        bn = (2./P) * spi.quad(lambda t: func(t) * np.sin(2 * np.pi * n * t / P), 0, P)[0]
        result.append((an, bn))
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
fig.suptitle(func_name + f"   with period P={P:.3e}")


#plot, in the range from BT to ET, the true f(t) in blue and the approximation in red
for N in range(1, maxN + 1):
    AB = compute_real_fourier_coeffs(f, N)
    #AB contains the list of couples of (an, bn) coefficients for n in 1..N interval.

    y_approx = fit_func_by_fourier_series_with_real_coeffs(t_range, AB)
    #y_approx contains the discrete values of approximation obtained by the Fourier series

    row = (N-1) // COLs
    col = (N-1) % COLs
    axs[row, col].set_title('case N=' + str(N))
    #axs[row, col].plot(t_range, y_true, color="blue", label="Original")
    #axs[row, col].plot(t_range, y_approx, color="red", label="Fourier approx")
    #axs[row, col].legend()
    if N == 1:
        axs[row, col].plot(t_range, y_true, color="blue", label="Original")
        axs[row, col].plot(t_range, y_approx, color="red", label="Fourier approx")
    else:
        axs[row, col].plot(t_range, y_true, color="blue")
        axs[row, col].plot(t_range, y_approx, color="red")
    
error_scipy = np.sqrt(np.mean((y_true - y_approx)**2))
error_str = f"{error_scipy:.3e}"

#fig.suptitle(script_name + " – " + func_name + f" (P={P})")
fig.legend(
    loc="lower center",
    ncol=2,
    bbox_to_anchor=(0.5, -0.02)
)
fig.text(0.5, -0.10, f"Convergence scipy: {error_str}", 
         ha="center", fontsize=10)
 
plt.show()

