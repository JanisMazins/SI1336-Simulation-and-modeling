import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
import os
import copy

# perform one step of relaxation
def relax_new(n, v, vnew, checker):
    for check in range(0,checker):
        for x in range(1,n):
            for y in range(1,n):
                if (x*(n+1) + y) % checker == check:
                    v[x,y] = (v[x-1][y] + v[x+1][y] + v[x][y-1] + v[x][y+1])*0.25

def relax_old(n, v, vnew, checker):
    for check in range(0,checker):
        for x in range(1,n):
            for y in range(1,n):
                if (x*(n+1) + y) % checker == check:
                    vnew[x,y] = (v[x-1][y] + v[x+1][y] + v[x][y-1] + v[x][y+1])*0.25

        # Copy back the new values to v
        # Note that you can directly store in v instead of vnew with Gauss-Seidel or checkerboard
        for x in range(1,n):
            for y in range(1,n):
                if (x*(n+1) + y) % checker == check:
                    v[x,y] = vnew[x,y]

def update(step):
    print(f"step: {step}")
    global n, v, checker

    # FuncAnimation calls update several times with step=0,
    # so we needs to skip the update with step=0 to get
    # the correct number of steps 
    if step > 0:
        relax(n, v, checker)
        rel_error = get_error(v, ans)
        print(rel_error)

    if step in save_at:
        fig.savefig(os.getcwd() + "\\figures\\4.2a\\" + f"frame_{step:04d}.png", dpi=200)
    
    im.set_array(v)
    return im,

def get_error(v, ans, e_type="rel"):
    abs_error = 0
    max_error_coords = (None, None)
    for j in range(v.shape[0]):
        for i in range(v.shape[1]):
            error = abs(ans[j, i] - v[j, i])
            if error > abs_error:
                abs_error = error
                max_error_coords = (j, i)
    if e_type == "abs":
        return abs_error
    elif e_type == "rel":
        rel_error = abs_error/ans[max_error_coords[0], max_error_coords[1]]
        return rel_error



# we generate nsteps+1 frames, because frame=0 is skipped (see above)


def animation():
    L = 19
    n = 10

    save_at = {1, 3, 5, 25, 50, 100}

    nsteps = 100

    v = 9*np.ones((n+1, n+1))
    ans = np.full((n+1, n+1), 10, dtype=float)

    for i in range(0,n+1):
        v[0,i] = 10.0
        v[n,i] = 10.0
        v[i,0] = 10.0
        v[i,n] = 10.0

    fig = plt.figure()
    ax = fig.add_subplot(111)
    im = ax.imshow(v, cmap=None, interpolation='nearest')
    fig.colorbar(im)

    checker = 1

    anim = animation.FuncAnimation(fig, update, frames=nsteps+1, interval=200, blit=True, repeat=False)
    plt.show()

def rel_tol_plot():
    checker = 1
    n = 10
    max_frame = 100
    frame_list = list(range(0,max_frame+1))

    vtemp = 9*np.zeros((n+1, n+1))
    vtemp[5,5] = 4
    vnewtemp = 9*np.zeros((n+1, n+1))
    vnewtemp[5,5] = 4

    v_list = [vtemp]
    vnew_list = [vnewtemp]
    ans_list = [np.full((n+1, n+1), 10, dtype=float)]
    relax_list = [relax_old, relax_new]
    boundary_list = ["10"]

    def set_boundary(v, btype):
        if btype == "10":
            for i in range(0,n+1):
                v[0,i] = 10.0
                v[n,i] = 10.0
                v[i,0] = 10.0
                v[i,n] = 10.0
        return

    rel_tol_lists = []
    for relax in relax_list:
        for idx in range(len(v_list)):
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

    legends = ["Simple relaxation", "Modified relaxation"]
    for i in range(len(v_list)*len(relax_list)):
        plt.plot(frame_list, rel_tol_lists[i], label=legends[i])
    plt.xlabel("Step number")
    plt.ylabel("Relative error")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    #animation()
    rel_tol_plot()
