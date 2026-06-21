from matplotlib import pyplot as plt
import numpy as np 
# error = (w0 + w1 * x[i] - y[i])**2
def fn_err(x, y, w0, w1):
    err_0 = w0 + w1 * x[0] - y[0]
    err_1 = w0 + w1 * x[1] - y[1]
    err_2 = w0 + w1 * x[2] - y[2]
    err_0_square = err_0**2
    err_1_square = err_1**2
    err_2_square = err_2**2
    sum = err_0_square + err_1_square + err_2_square
    return sum 
# error = (w0 + w1 * x[i] - y[i])**2
# d error / dw0 = 2(w0 + w1 * x[i] - y[i])
def dfn_w0(x, y, w0, w1):
    err_0 = 2 * (w0 + w1 * x[0] - y[0])
    err_1 = 2 * (w0 + w1 * x[1] - y[1])
    err_2 = 2 * (w0 + w1 * x[2] - y[2])
    sum = err_0 + err_1 + err_2
    return sum
# error = (w0 + w1 * x[i] - y[i])**2
# d error / dw1 = 2(w0 + w1 * x[i] - y[i]) * x[i]
def dfn_w1(x, y, w0, w1):
    err_0 = 2 * (w0 + w1 * x[0] - y[0]) * x[0]
    err_1 = 2 * (w0 + w1 * x[1] - y[1]) * x[1]
    err_2 = 2 * (w0 + w1 * x[2] - y[2]) * x[2]
    sum = err_0 + err_1 + err_2
    return sum
x = np.array([1, 2, 4])
y = np.array([1, 3, 3])
plt.title("Gradient Descent")
plt.ylabel('error function')
plt.xlabel('w0')
pause_time = 0.001

w0_low = 0
w0_high = 2
plt.xlim(w0_low, w0_high)
err_low = 0
err_high = 5
plt.ylim(err_low, err_high)

p1 = []
q1 = []
w1 = 0.57
for i in range(200):
	w0 = i/100+0.01
	p1.append(w0)
	q1.append(fn_err(x, y, w0, w1))
	plt.plot(p1, q1, color = 'red')
	plt.pause(pause_time)

p2 = []
q2 = []
w0 = 2
w1 = 0.57
p2.append(w0)
q2.append(fn_err(x, y, w0, w1))
learning_rate = 0.02
for i in range(60):
    w0 = w0 - learning_rate * dfn_w0(x, y, w0, w1)
    p2.append(w0)
    q2.append(fn_err(x, y, w0, w1))
    plt.scatter(p2, q2, c = 'blue')
    plt.pause(pause_time)

s_w0 = "{0:.2f}".format(w0)
s_w1 = "{0:.2f}".format(w1)
s_err = "{0:.2f}".format(fn_err(x,y,w0,w1))
plt.title('w0 = ' + s_w0 + ', w1 = ' + s_w1 + ', error = ' + s_err)
plt.pause(pause_time)
plt.show()

