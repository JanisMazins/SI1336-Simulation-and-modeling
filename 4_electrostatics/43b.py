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


def hist_plots():
    L = 10
    n = 10
    m_vals = (100, 1000)
    x0_list = ((int(n/2), int(n/2)), 
    (int(n/2), int(n/3)), 
    (int(n/2), int(n/2.5)),
    (int(n/2), int(n/5)), 
    (int(n/2), int(n/10)),
    (int(n/2.5), int(n/2)),
    (int(n/3), int(n/2)),
    (int(n/5), int(n/2)),
    (int(n/10), int(n/2))
    )
    k = 1000
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        
    v_b = np.empty((n+1, n+1))

    for i in range(0,n+1):
        v_b[i,0] = 5.0
        v_b[i,n] = 5.0
    for i in range(0,n+1):
        v_b[0,i] = 10.0
        v_b[n,i] = 10.0

    ans = get_ans("105105", L, n, reltol=10**-16)

    x0_results = []

    for x0 in x0_list:
        print(f"x0={x0}")
        results = []
        hist_results = []

        for m in m_vals:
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
                x0x, x0y = x0
                exact = ans[x0y, x0x]
                rel_error = abs(exact - V_approx)/exact
                V_list.append(V_approx)
                error_list.append(rel_error)
            results.append((sum(V_list)/len(V_list), sum(error_list)/len(error_list)))
            hist_results.append((V_list, error_list))

        x0_results.append((results, hist_results))

    for idx, x0 in enumerate(x0_list):
        results, hist_results = x0_results[idx]
        fig, axs = plt.subplots(1, 2, figsize=(12, 4), num=f"{x0}")
        
        fig.suptitle(f"(x,y) = {x0}")

        """axs[0].set_title("Analytical comparison")
        x0x, x0y = x0
        exact = ans[x0y, x0x]
        axs[0].plot(0, exact, "gx", label=f"Analytically V{x0}={round(exact, 2)}")
        for idx, m in enumerate(m_vals):
            V, error = results[idx]
            axs[0].plot(0, V, "o", label=f"n={m}")
        axs[0].legend()"""

        axs[0].set_title("Relative errors per run")
        axs[0].set_xlabel("Relative error")
        axs[0].set_ylabel("Samples")
        for idx, m in enumerate(m_vals):
            _, errors = hist_results[idx]
            _, _, patches = axs[0].hist(errors, label=f"n={m}")
            _, avg_error = results[idx]
            axs[0].axvline(x=avg_error, color=patches[0].get_facecolor(), label=f"mean error = {round(avg_error, 6)}")
        axs[0].legend()
        
        axs[1].set_title("Potential estimates with random walks")
        axs[1].set_xlabel("Potential [V]")
        axs[1].set_ylabel("Samples")
        for idx, m in enumerate(m_vals):
            potentials, _ = hist_results[idx]
            _, _, patches = axs[1].hist(potentials, label=f"n={m}")
            avg_potential, _ = results[idx]
            axs[1].axvline(x=avg_potential, color=patches[0].get_facecolor(), label=f"mean V = {round(avg_potential, 3)}")
        axs[1].legend()
    
    plt.show()


def convergence_plots():
    L = 10
    n = 10
    m_vals = np.linspace(1, 100, 101).astype(int)
    x0_list = ((int(n/2), int(n/2)), 
    (int(n/2), int(n/3)), 
    (int(n/2), int(n/2.5)),
    (int(n/2), int(n/5)), 
    (int(n/2), int(n/10)),
    )
    """
    (int(n/2.5), int(n/2)),
    (int(n/3), int(n/2)),
    (int(n/5), int(n/2)),
    (int(n/10), int(n/2))
    )"""
    k = 250
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        
    v_b = np.empty((n+1, n+1))

    for i in range(0,n+1):
        v_b[i,0] = 5.0
        v_b[i,n] = 5.0
    for i in range(0,n+1):
        v_b[0,i] = 10.0
        v_b[n,i] = 10.0

    ans = get_ans("105105", L, n, reltol=10**-16)

    x0_results = []
    
    
    for x0 in x0_list:
        print(f"x0={x0}")
        results = []

        for m in m_vals:
            print(f"m={m}")
            error_list = []
            for i in range(k): #Average over k runs 
                vb_list = []
                for i in range(m):
                    x, y = x0
                    while 0 < x < n and 0 < y < n:
                        x, y = walk(x, y) 
                    vb_list.append(v_b[y, x])
                V_approx = sum(vb_list)/len(vb_list)
                x0x, x0y = x0
                exact = ans[x0y, x0x]
                rel_error = abs(exact - V_approx)/exact
                error_list.append(rel_error)
            results.append(sum(error_list)/len(error_list))

        x0_results.append(results)
    
    for idx, x0 in enumerate(x0_list):
        plt.figure("Convergence plot")
        results = x0_results[idx]
        plt.plot(m_vals, results, label=f"x0={x0}")
        plt.legend()

        m, b = np.polyfit(np.log(m_vals), np.log(results), 1)
        f = lambda x: np.e**b*x**m
        plt.figure("Fit plot")
        plt.plot(m_vals, f(m_vals), label=f"$y_{{{x0}}}$ = [{round(np.e**b, 3)}]*n^[{round(m, 3)}]")
        plt.legend()

    plt.figure("Convergence plot")
    plt.xlabel("n")
    plt.ylabel("relative error")

    plt.figure("Fit plot")
    plt.xlabel("n")
    plt.ylabel("relative error")

    plt.show()

    
        

if __name__ == "__main__":
    #hist_plots()
    convergence_plots()