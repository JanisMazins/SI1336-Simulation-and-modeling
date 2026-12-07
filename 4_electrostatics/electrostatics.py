import numpy as np 
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d
import copy
from matplotlib.animation import FuncAnimation

class LaplaceArea():
    def __init__(
        self, 
        x_dim = 9, 
        y_dim = 9, 
        init_vals = 9, 
        b_right = 10*np.ones(9),
        b_up = 10*np.ones(9),
        b_left = 10*np.ones(9),
        b_down = 10*np.ones(9),
        ans = None,
        saving_steps = False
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

        if type(ans) in (int, float):
            self.ans = np.full((x_dim + 2, y_dim + 2), ans, dtype=float)

        self.x_dim = x_dim
        self.y_dim = y_dim
        self.n_steps = 0
        self.z_vals = np.empty((1, x_dim + 2, y_dim + 2))
        self.saving_steps = saving_steps
        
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
        
        self.n_steps += 1

        if self.saving_steps:
            self.z_vals = np.concatenate((self.z_vals, copy.deepcopy(self.grid)[np.newaxis, :, :]), axis=0)
        return

    def get_max_error(self, e_type):
        max_error = 0
        max_error_coords = (None, None)
        for j in range(self.grid.shape[0]-2):
            j += 1
            for i in range(self.grid.shape[1]-2):
                i += 1

                error = abs(self.ans[j, i] - self.grid[j, i])
                if error > max_error:
                    max_error = error
                    max_error_coords = (j, i)
        if e_type == "numerical":
            return max_error
        elif e_type == "accuracy":
            accuracy = max_error/self.ans[max_error_coords[0], max_error_coords[1]]
            return accuracy


def plot_grid(L):
    grid = L.grid
    y, x = grid.shape
    
    x, y = np.meshgrid(
    np.linspace(0, x - 1, x),
    np.linspace(0, y - 1, y)
    )

    fig = plt.figure(figsize=(15, 13))
    ax = plt.axes(projection='3d')

    surf = ax.plot_surface(x, y, grid, cmap='viridis', alpha=0.8)

    ax.set_zticks([])
    fig.colorbar(surf, ax=ax, label='V(x, y)')
    ax.set_aspect('equal')

    max_error = L.get_max_error("numerical")
    accuracy = L.get_max_error("accuracy")
    n_steps = L.n_steps

    plt.figtext(0.4, 0.8, f"Maximum error = {round(max_error, 5)}, accuracy = {round(100*accuracy, 5)}%, number of steps = {n_steps}", wrap=True)
    plt.show()

def animate_grid(L, ms_per_frame=10):
    x_dim = L.x_dim
    y_dim = L.y_dim
    z_vals = L.z_vals
    iterations = L.n_steps

    x, y = np.meshgrid(
    np.linspace(0, x_dim + 1, x_dim + 2),
    np.linspace(0, y_dim + 1, y_dim + 2)
    )

    fig = plt.figure(figsize=(15, 13))
    ax = fig.add_subplot(111, projection='3d')
    surf = [None]
    label = [None]

    max_z = np.max(z_vals[:, 1:-1, 1:-1])
    min_z = np.min(z_vals[:, 1:-1, 1:-1])

    ax.set_xlim(0, x_dim)
    ax.set_ylim(0, y_dim)
    ax.set_zlim(min_z, max_z)

    def update(i):
        if surf[0] is not None:
            surf[0].remove()
        if label[0] is not None:
            label[0].remove()

        ax.set_aspect('equal')

        z = z_vals[i, :, :]

        print(z.shape)

        surf[0] = ax.plot_surface(
            x, y, z,
            cmap='viridis',
            edgecolor='none'
        )
        label[0] = fig.colorbar(surf[0], ax=ax, label='V(x, y)')
        ax.set_title(f"Iteration={i}")
        return surf[0]

    animation = FuncAnimation(fig, update, frames=iterations, interval=ms_per_frame)
    plt.show()

    



def e_41a():
    steps = 500

    x_dim = 9
    y_dim = 9
    ans = 10
    b_right = ans*np.ones(y_dim)
    b_up = ans*np.ones(x_dim)
    b_left = ans*np.ones(y_dim)
    b_down = ans*np.ones(x_dim)

    L = LaplaceArea(
        x_dim = x_dim, 
        y_dim = y_dim, 
        b_right = b_right,
        b_up = b_up,
        b_left = b_left,
        b_down = b_down,
        ans = ans,
        saving_steps = True
    )

    for i in range(steps):
        L.step()
        accuracy = L.get_max_error("accuracy")
        if accuracy < 0.01:
            break
    
    animate_grid(L, ms_per_frame=200)

def e_41b():
    steps = 10

    x_dim = 9
    y_dim = 9
    ans = 10
    b_right = ans*np.ones(y_dim)
    b_up = ans*np.ones(x_dim)
    b_left = ans*np.ones(y_dim)
    b_down = ans*np.ones(x_dim)
    init_vals = np.zeros((x_dim, y_dim))
    init_vals[4, 4] = 4

    L = LaplaceArea(
        x_dim = x_dim, 
        y_dim = y_dim, 
        init_vals = init_vals,
        b_right = b_right,
        b_up = b_up,
        b_left = b_left,
        b_down = b_down,
        ans = ans,
        saving_steps = True
    )

    for i in range(steps):
        L.step()
        accuracy = L.get_max_error("accuracy")
        """if accuracy < 0.01:
            break"""
    
    animate_grid(L, ms_per_frame=1000)
    

if __name__ == "__main__":
    e_41a()
    #e_41b()



