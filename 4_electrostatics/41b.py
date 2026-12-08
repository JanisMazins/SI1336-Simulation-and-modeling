import numpy as np
import matplotlib.pyplot as plt

def relax(n, v, vnew, checker):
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

max_n = 52
n_list = list(range(3,max_n))
iter_list = []

for n in range(3, max_n):
    print(f"n: {n}/{n_list[-1]}")

    v = 9*np.ones((n+1, n+1))
    vnew = 9*np.ones((n+1, n+1))

    ans = np.full((n+1, n+1), 10, dtype=float)

    # Set the boundary conditions
    for i in range(0,n+1):
        v[0,i] = 10.0
        v[n,i] = 10.0
        v[i,0] = 10.0
        v[i,n] = 10.0

    rel_error = 0
    iteration = 0

    while True:
        iteration += 1
        relax(n, v, vnew, 1)
        rel_error = get_error(v, ans, e_type="rel")
        if 0 < rel_error < 0.01:
            break

    iter_list.append(iteration)

m, b = np.polyfit(np.log(n_list), np.log(iter_list), 1)
f = lambda x: np.e**b*x**m

for text in [f"n={a - 1}: {iter_list[i]} iterations" for i, a in enumerate(n_list)]:
    print(text)

plt.plot(n_list, iter_list, label="Iterations vs n")
plt.plot(n_list, f(n_list), label=f"y = {round(np.e**b, 3)}*n^[{round(m, 3)}]")
plt.xlabel("n")
plt.ylabel("Number of iterations")
plt.legend()
plt.show()




    