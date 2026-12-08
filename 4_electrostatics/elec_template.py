import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
import os

L = 19

# The grid is n+1 points along x and y, including boundary points 0 and n
n = 10

# The grid spacing is L/n

save_at = {1, 3, 5, 25, 50, 100}


# The number of iterations
nsteps = 100

# Initialize the grid to 0
v = 9*np.ones((n+1, n+1))
vnew = 9*np.ones((n+1, n+1))

"""v[5, 5] = 4
vnew[5, 5] = 4"""

ans = np.full((n+1, n+1), 10, dtype=float)

# Set the boundary conditions
for i in range(0,n+1):
    v[0,i] = 10.0
    v[n,i] = 10.0
    v[i,0] = 10.0
    v[i,n] = 10.0

fig = plt.figure()
ax = fig.add_subplot(111)
im = ax.imshow(v, cmap=None, interpolation='nearest')
fig.colorbar(im)

# checker=1: no checkboard, checker=2: checkerboard (note: n should be even)
checker = 1

# perform one step of relaxation
def relax(n, v, checker):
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
        """rel_error = get_error(v, ans)
        print(rel_error)
        if 0 < rel_error < 0.01:
            return"""

    if step in save_at:
        fig.savefig(os.getcwd() + "\\figures\\4.1a\\" + f"frame_{step:04d}.png", dpi=200)
    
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


anim = animation.FuncAnimation(fig, update, frames=nsteps+1, interval=200, blit=True, repeat=False)
plt.show()

