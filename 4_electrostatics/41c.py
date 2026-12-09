import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
import os
import copy
from helper import get_ans, get_error, plot_grid

#-----------------------------------------
"""
L = 10
n = 10
save_at = {}

nsteps = 500

v = 10*np.ones((n+1, n+1))
vnew = 10*np.ones((n+1, n+1))

ans = get_ans("0101010", L, n, reltol=10**-16)

for i in range(0,n+1):
    v[i,0] = 10.0
    v[i,n] = 10.0
for i in range(0,n+1):
    v[0,i] = 10.0
    v[n,i] = 0.0

fig = plt.figure()
ax = fig.add_subplot(111)
im = ax.imshow(v, cmap=None, interpolation='nearest')
fig.colorbar(im)

checker = 1

def relax(n, v, checker):
    for check in range(0,checker):
        for x in range(1,n):
            for y in range(1,n):
                if (x*(n+1) + y) % checker == check:
                    vnew[x,y] = (v[x-1][y] + v[x+1][y] + v[x][y-1] + v[x][y+1])*0.25

        for x in range(1,n):
            for y in range(1,n):
                if (x*(n+1) + y) % checker == check:
                    v[x,y] = vnew[x,y]

def update(step):
        print(f"step: {step}")
        global n, v, checker

        if step > 0:
            relax(n, v, checker)
            abs_error = get_error(v, ans, e_type="abs")
            print(abs_error)
            if 0 < abs_error < 0.1:
                fig.savefig(os.getcwd() + "\\figures\\4.1c\\" + f"frame_{step:04d}_0101010.png", dpi=200)
                return

        im.set_array(v)
        return im,
"""
#-----------------------------------------

def get_equipotential():
    L = 100
    n = 100
    ans = get_ans("0101010", L, n, reltol=10**-16)
    plot_grid(n + 1, ans, below=False)
    return

def get_sim_equipotential():
    anim = animation.FuncAnimation(fig, update, frames=nsteps+1, interval=200, blit=True, repeat=False)
    plt.show()


if __name__ == "__main__":
    get_equipotential()
    #get_sim_equipotential()