import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit


x = [
    2,
    1,
    0.5,
    0.25,
    0.125,
    0.0625,
    0.03125
]
y = [
    0.011927 ,
    0.010978 ,
    0.011051 ,
    0.009516 ,
    0.009000 ,
    0.009000 ,
    0.009000 
]

# x = [n/3 for n in x]
# y = [n/0.15 for n in y]
# y = [1 / n for n in y]
x = [np.log(n) for n in x]
# y = [np.power(np.e,n) for n in y]


x_error = [
    0.0400 ,
    0.0400 ,
    0.0267 ,
    0.0229 ,
    0.0213 ,
    0.0206 ,
    0.0203 
]

y_error = [
    2.73E-03,
    1.73E-03,
    1.52E-03,
    8.47E-04,
    6.36E-04,
    6.39E-04,
    5.35E-04
]
plt.errorbar(x, y, yerr=y_error, xerr=x_error, fmt='o', color='b', ecolor='g', capsize=5)
# plt.scatter(x, y, color='b', label='Data Points')

def fit_function(x, a, b, c):
    # return a*b*x/(x+10*b)
    return a**(b*x)+c
    return a*np.log(x) + b
    return a / (1 + b*np.e**(-c*x)) + d

# valid = len(x)
valid = 4
# Fit the curve
popt, pcov = curve_fit(fit_function, x[:valid], y[:valid], maxfev=1000000)

# Generate fitted y values
fitted_y = [fit_function(n, *popt) for n in x]
# fitted_y = [function(n) for n in x]

print(f"Fitted parameters: a = {popt[0]}, b = {popt[1]}")

# Plot the fitted curve as a smooth line
x_smooth = np.linspace(min(x), max(x), 500)
fitted_y_smooth = [fit_function(n, *popt) for n in x_smooth]
# fitted_y_smooth = [function(n) for n in x_smooth]
plt.plot(x_smooth, fitted_y_smooth, label='Fitted Curve', color='r')

# Calculate and print the correlation coefficient
correlation_matrix = np.corrcoef(y, fitted_y)
correlation_coefficient = correlation_matrix[0, 1]
print(f"Correlation coefficient: {correlation_coefficient}")

# plt.xscale('log')
# plt.xlim(0)
plt.ylim(0.004)
plt.ylabel(r'Buffering capacity (mol)')
plt.xlabel('Natural log of concentration of acetic acid (ln(M))')
# plt.title(r'Buffering capacity vs Concentration of acetic acid')
plt.legend()
plt.grid(True)
plt.show()