from matplotlib import pyplot as plt

plt.xlim(-3, 3)
plt.ylim(0, 7)

pause_time = 0.001
p1 = []
q1 = []
for i in range(400):
	x = -2+i/100
	y = x**2 + 2
	p1.append(x)
	q1.append(y)
	plt.plot(p1, q1, color = 'red')
	plt.pause(pause_time)
plt.show()


