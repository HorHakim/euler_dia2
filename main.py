import matplotlib.pyplot as plt
import math

h = 0.1
x_start, x_end = 0, 5

X = [x_start]
F = [1]

number_points = int((x_end - x_start) / h)


for index_point in range(0, number_points):
	x_value = x_start + index_point * h
	f_value = (1 + h) * F[-1]

	X.append(x_value)
	F.append(f_value)


F_real_values = [math.exp(x_value) for x_value in X]




plt.figure(figsize=(15,6))
plt.plot(X, F, "b")
plt.plot(X, F_real_values, "r")
plt.show()