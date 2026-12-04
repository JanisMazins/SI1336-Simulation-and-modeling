import numpy as np 
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d
import copy

class LaplaceArea():
    def __init__(
        self, 
        x_dim = 9, 
        y_dim = 9, 
        init_vals = 9, 
        b_right = 10*np.ones(9),
        b_up = 10*np.ones(9),
        b_left = 10*np.ones(9),
        b_down = 10*np.ones(9)
    ):
        if type(init_vals) in (int, float): 
            self.grid = np.full((x_dim, y_dim), init_vals, dtype=float)
        else:
            self.grid = init_vals

        #Put the boundary conditions into the grid
        self.grid = np.hstack((b_left[:, None], self.grid, b_right[:, None]))
        b_up = np.hstack((np.array([[None]]), b_up[None, :], np.array([[None]])))
        b_down = np.hstack((np.array([[None]]), b_down[None, :], np.array([[None]])))
        self.grid = np.vstack((b_up, self.grid, b_down))
        
    def step(self):
        key = copy.deepcopy(self.grid)

        for j in range(self.grid.shape[0]-2):
            j += 1
            for i in range(self.grid.shape[1]-2):
                i += 1

                right = key[j][i+1]
                up = key[j+1][i]
                left = key[j][i-1]
                down = key[j-1][i]

                self.grid[j][i] = (right + up + left + down)/4
        return

def plot_grid(grid):
    y_dim, x_dim = grid.shape
    
    x, y = np.meshgrid(
    np.linspace(0, x_dim - 1, x_dim),
    np.linspace(0, y_dim - 1, y_dim)
    )

    fig = plt.figure(figsize=(15, 13))
    ax = plt.axes(projection='3d')

    surf = ax.plot_surface(x, y, grid, cmap='cool', alpha=0.8)

    ax.set_zticks([])
    fig.colorbar(surf, ax=ax, label='V(x, y)')
    ax.set_aspect('equal')
    plt.show()

    



def e_41a():
    steps = 10000

    x_dim = 99
    y_dim = 99
    b_right = 10*np.ones(99)
    b_up = 10*np.ones(99)
    b_left = 10*np.ones(99)
    b_down = 10*np.ones(99)

    L = LaplaceArea(
        x_dim = x_dim, 
        y_dim = y_dim, 
        b_right = b_right,
        b_up = b_up,
        b_left = b_left,
        b_down = b_down
    )

    for i in range(steps):
        L.step()
    
    plot_grid(L.grid)
    

if __name__ == "__main__":
    e_41a()



