import matplotlib.pyplot as plt
import matplotlib.animation as animation

fig = plt.figure()
ax1 = fig.add_subplot(1, 1, 1)

Xs = range(0, 5)
Ys = range(4, 9)
ax1.clear()
ax1.plot(Xs, Ys)

ani = animation.FuncAnimation(fig, animate, interval = 1000)
plt.show()