import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
import os
import copy
from helper import get_ans, get_error

def plot_grid(n, z_vals, below=False):
    
    x, y = np.meshgrid(
    np.linspace(0, n - 1, n),
    np.linspace(0, n - 1, n)
    )

    fig = plt.figure(figsize=(9, 7))
    ax = plt.axes(projection='3d')

    surf = ax.plot_surface(x, y, z_vals, cmap='viridis', alpha=0.8)

    ax.set_zticks([])
    fig.colorbar(surf, ax=ax, label='V(x, y)')
    ax.set_aspect('equal')
    ax.set_xlabel("x")
    ax.set_ylabel("y")

    if below:
        ax.view_init(elev=-90, azim=-90) #elev=25, azim=52 for 0101010

    fig.tight_layout()
    plt.show()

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
    ans = get_ans("0101010", 10, 10, reltol=10**-16)
    plot_grid(11, ans, below=True)
    return

def get_sim_equipotential():
    anim = animation.FuncAnimation(fig, update, frames=nsteps+1, interval=200, blit=True, repeat=False)
    plt.show()


if __name__ == "__main__":
    get_equipotential()
    #get_sim_equipotential()