import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
import os
from helper import get_error, plot_grid, get_ans
import random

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


def main():
    L = 10
    n = 10
    m_vals = (100, 1000)
    x0 = (int(n/2), int(n/2))
    k = 1000

    v_b = np.empty((n+1, n+1))

    for i in range(0,n+1):
        v_b[i,0] = 5.0
        v_b[i,n] = 5.0
    for i in range(0,n+1):
        v_b[0,i] = 10.0
        v_b[n,i] = 10.0

    ans = get_ans("105105", L, n, reltol=10**-16)

    results = []
    hist_results = []

    for m in m_vals:
        print(f"m={m}")
        V_list = []
        error_list = []
        for i in range(k): #Average over k runs 
            vb_list = []
            for i in range(m):
                x, y = x0
                while 0 < x < n and 0 < y < n:
                    x, y = walk(x, y) 
                vb_list.append(v_b[y, x])
            V_approx = sum(vb_list)/len(vb_list)
            rel_error = abs(ans[x0] - V_approx)/ans[x0]
            V_list.append(V_approx)
            error_list.append(rel_error)
        results.append((sum(V_list)/len(V_list), sum(error_list)/len(error_list)))
        hist_results.append((V_list, error_list))

    plt.plot(0, ans[x0], "gx", label="Analytically")
    for idx, m in enumerate(m_vals):
        V, error = results[idx]
        plt.plot(0, V, "o", label=f"n={m}, error = {round(error, 6)}")
    plt.legend()
    plt.tight_layout()

    plt.figure("errors")
    plt.title("Relative errors per run")
    plt.xlabel("Relative error")
    plt.ylabel("Samples")
    for idx, m in enumerate(m_vals):
        _, errors = hist_results[idx]
        _, _, patches = plt.hist(errors, label=f"m={m}")
        _, avg_error = results[idx]
        plt.axvline(x=avg_error, color=patches[0].get_facecolor(), label=f"mean error = {round(avg_error, 6)}")
    plt.legend()
    

    plt.figure("potentials")
    plt.title("Potential estimates with random walks")
    plt.xlabel("Potential [V]")
    plt.ylabel("Samples")
    for idx, m in enumerate(m_vals):
        potentials, _ = hist_results[idx]
        _, _, patches = plt.hist(potentials, label=f"m={m}")
        avg_potential, _ = results[idx]
        plt.axvline(x=avg_potential, color=patches[0].get_facecolor(), label=f"mean V = {round(avg_potential, 6)}")
    plt.legend()
    
    plt.show()
    
        

if __name__ == "__main__":
    main()