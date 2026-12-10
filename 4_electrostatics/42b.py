import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
import os
import copy
from helper import get_ans, get_error, plot_grid

def relax_old(n, v, vnew, checker):
    for check in range(0,checker):
        for x in range(1,n):
            for y in range(1,n):
                if (x*(n+1) + y) % checker == check:
                    vnew[x,y] = (v[x-1][y] + v[x+1][y] + v[x][y-1] + v[x][y+1])*0.25

        for x in range(1,n):
            for y in range(1,n):
                if (x*(n+1) + y) % checker == check:
                    v[x,y] = vnew[x,y]

def relax_new(n, v, vnew, checker):
    for check in range(0,checker):
        for x in range(1,n):
            for y in range(1,n):
                if (x*(n+1) + y) % checker == check:
                    v[x,y] = (v[x-1][y] + v[x+1][y] + v[x][y-1] + v[x][y+1])*0.25

#--------------------------------
"""
L = 10
n = 10

save_at = {}

nsteps = 100

v = 10*np.ones((n+1, n+1))
vnew = 10*np.ones((n+1, n+1))
ans = get_ans("0101010", L, n)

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

temp = []

def update(step):
    print(f"step: {step}")
    global n, v, checker

    if step > 0:
        relax_old(n, v, vnew, checker)
        rel_error = get_error(v, ans)

    if step in save_at:
        fig.savefig(os.getcwd() + "\\figures\\4.2a\\" + f"frame_{step:04d}.png", dpi=200)
    
    im.set_array(v)
    return im,
"""
#--------------------------------

def animate():
    anim = animation.FuncAnimation(fig, update, frames=nsteps+1, interval=100, blit=True, repeat=False)
    plt.show()

def rel_tol_plot():
    L = 10
    n = 10
    max_frame = 1000
    frame_list = list(range(0,max_frame+1))

    vtemp = 9*np.zeros((n+1, n+1))
    vtemp[5,5] = 4
    vnewtemp = 9*np.zeros((n+1, n+1))
    vnewtemp[5,5] = 4

    v_list = [9*np.ones((n+1, n+1)), 
    vtemp, 
    10*np.zeros((n+1, n+1)),
    10*np.zeros((n+1, n+1))
    ]

    vnew_list = [9*np.ones((n+1, n+1)),
    vnewtemp, 
    10*np.zeros((n+1, n+1)),
    10*np.zeros((n+1, n+1))
    ]

    ans_list = [np.full((n+1, n+1), 10, dtype=float), 
    np.full((n+1, n+1), 10, dtype=float),
    get_ans("105105", L, n, reltol=10**-16),
    get_ans("0101010", L, n, reltol=10**-16)
    ]

    """relax_list = [relax_old, relax_new]
    checker_list = [1, 2]"""

    relax_checker_list = [(relax_old, 1), (relax_new, 1), (relax_new, 2)]

    boundary_list = ["10a", "10b", "105105", "0101010"]

    def set_boundary(v, btype):
        if btype == "10a" or btype == "10b":
            for i in range(0,n+1):
                v[0,i] = 10.0
                v[n,i] = 10.0
                v[i,0] = 10.0
                v[i,n] = 10.0
        elif btype == "105105":
            for i in range(0,n+1):
                v[i,0] = 5.0
                v[i,n] = 5.0
            for i in range(0,n+1):
                v[0,i] = 10.0
                v[n,i] = 10.0
        elif btype == "0101010":
            for i in range(0,n+1):
                v[i,0] = 10.0
                v[i,n] = 10.0
            for i in range(0,n+1):
                v[0,i] = 10.0
                v[n,i] = 0.0
        return

    rel_tol_lists = []
    
    for idx in range(len(v_list)):
        for relax, checker in relax_checker_list:
            print(f"{boundary_list[idx]}")
            temp_rel_error_list = []
            v = v_list[idx].copy()
            vnew = vnew_list[idx].copy()
            ans = ans_list[idx]
            set_boundary(v, boundary_list[idx])
            for i in range(0, max_frame+1):
                relax(n, v, vnew, checker)
                rel_error = get_error(v, ans, e_type="rel")
                temp_rel_error_list.append(rel_error)
            rel_tol_lists.append(temp_rel_error_list)

    legends = ["Simple relaxation", "Modified relaxation", "Checker"]
    titles = ["Initial values in 4.1 a)", "Initial values in 4.1 b)", "Initial values 5 - 10 - 5 - 10", "Initial values 0 - 10 - 10 - 10"]

    ii = 0
    for i in range(len(v_list)):
        plt.figure(titles[i])
        for j in range(len(relax_checker_list)):
            plt.loglog(frame_list, rel_tol_lists[ii], label=legends[j])
            ii += 1
        plt.legend()
        plt.xlabel("Step number")
        plt.ylabel("Relative error")
    plt.show()


if __name__ == "__main__":
    #animate()
    rel_tol_plot()
