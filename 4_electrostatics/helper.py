import numpy as np
import matplotlib.pyplot as plt
import random

def get_ans(btype, L, n, reltol=10**-6, print_m=False):
    def eval_105105(x, y, m, L):
            pi = np.pi
            return 20/(m*pi)*np.cosh(m*pi/L*(y - L/2))/np.cosh(m*pi/2)*np.sin(m*pi*x/L)
    
    def eval_0101010(x, y, m, L):
            pi = np.pi
            return -40/(m*pi*np.sinh(m*pi))*np.sinh(m*pi*y/L)*np.sin(m*pi*x/L)

    if btype == "105105":
        ans = np.full((n+1, n+1), 5, dtype=float)
        for i in range(0,n+1):
            ans[0,i] = 10.0
            ans[n,i] = 10.0
        evaluate = eval_105105
    elif btype == "0101010":
        ans = np.full((n+1, n+1), 10, dtype=float)
        for i in range(0,n+1):
            ans[n,i] = 0.0
        evaluate = eval_0101010

    m = 1
    temp = np.full((n+1, n+1), np.inf, dtype=float)
    while np.linalg.norm((temp - ans).ravel(), np.inf)/np.linalg.norm(ans.ravel(), np.inf) > reltol:
        if print_m:
            print(f"m={m}")
        temp = ans.copy()
        for j in range(1, n):
            for i in range(1, n):
                ans[j, i] += evaluate(i, j, m, L)
        m += 2

    return ans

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

def walk(x, y):
    n = random.randint(0, 3)

    match n:
        case 0:
            x += 1
        case 1:
            x -= 1
        case 2:
            y += 1
        case 3:
            y -= 1

    return x, y