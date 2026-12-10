import numpy as np
import matplotlib.pyplot as plt
from helper import get_ans, walk, plot_grid
import random
import copy
import pickle
from itertools import combinations

def get_V(x0_list, b_list, G, v, coords="all"):
    if coords == "all":
        for x0 in x0_list:
            V_list = []
            for b in b_list:
                V_list.append(G[x0][b]*v[b])
            v[x0] = sum(V_list)/100000
        return v
    else:
        V_list = []
        for b in b_list:
            V_list.append(G[coords][b]*v[b])
        v[coords] = sum(V_list)/100000
    return v[coords]

def main():
    L = 10
    n = 10
    site_to_check = (3, 5)

    with open("G.pkl", "rb") as f:
        G = pickle.load(f)
    
    v_org = np.empty((n+1, n+1))
    
    for i in range(1,n):
        v_org[i,0] = 5.0
        v_org[i,n] = 5.0
    for i in range(1,n):
        v_org[0,i] = 10.0
        v_org[n,i] = 10.0

    x_list, y_list = np.linspace(1, n-1, n-1), np.linspace(1, n-1, n-1)

    x0_list = []
    for x in x_list:
        for y in y_list:
            x0_list.append((int(x), int(y)))

    b_list_1 = [(i, 0) for i in range(1, n)]
    b_list_2 = [(i, n) for i in range(1, n)]
    b_list_3 = [(0, i) for i in range(1, n)]
    b_list_4 = [(n, i) for i in range(1, n)]

    b_list = b_list_1 + b_list_2 + b_list_3 + b_list_4

    C = list(combinations(b_list, 5))

    max_V = 0
    max_sites = ()

    for i, sites in enumerate(C):
        print(f"Iteration: {i+1}/{len(C)}")
        v = v_org.copy()
        for site in sites:
            v[site] = 20

        v_at_site = get_V(x0_list, b_list, G, v, coords=site_to_check)
        
        if max_V < v_at_site:
            max_V = v_at_site
            max_sites = sites
    
    print("max sites:")
    print(max_sites)

    print(f"max V: {max_V}")
    print(f"site to check: {site_to_check}")

    for site in max_sites:
        v_org[site] = 20

    v = get_V(x0_list, b_list, G, v_org)    
    
    plot_grid(n+1, v)

def check_with_sites():
    sites = ((4, 10), (0, 3), (0, 4), (0, 5), (0, 6)) #(3, 5)
    #sites = ((3, 0), (4, 0), (5, 0), (6, 0), (7, 0)) #(5, 3)
    #sites = ((3, 0), (4, 0), (5, 0), (6, 0), (7, 0)) #test
    L = 10
    n = 10
    site_to_check = (3, 5)

    with open("G.pkl", "rb") as f:
        G = pickle.load(f)
    
    v_org = np.empty((n+1, n+1))
    
    for i in range(1,n):
        v_org[i,0] = 5.0
        v_org[i,n] = 5.0
    for i in range(1,n):
        v_org[0,i] = 10.0
        v_org[n,i] = 10.0

    x_list, y_list = np.linspace(1, n-1, n-1), np.linspace(1, n-1, n-1)

    x0_list = []
    for x in x_list:
        for y in y_list:
            x0_list.append((int(x), int(y)))

    b_list_1 = [(i, 0) for i in range(1, n)]
    b_list_2 = [(i, n) for i in range(1, n)]
    b_list_3 = [(0, i) for i in range(1, n)]
    b_list_4 = [(n, i) for i in range(1, n)]

    b_list = b_list_1 + b_list_2 + b_list_3 + b_list_4
    for site in sites:
        v_org[site] = 20
    
    v = get_V(x0_list, b_list, G, v_org)  

    print(v[site_to_check])  
    
    plot_grid(n+1, v, below=False)


    
if __name__ == "__main__":
    #main()
    check_with_sites()