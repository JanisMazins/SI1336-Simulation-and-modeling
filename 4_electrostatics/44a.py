import numpy as np
import matplotlib.pyplot as plt
from helper import get_ans, walk
import random
import copy
import pickle

def get_G():
    L = 10
    n = 10
    m = 100000
    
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
    
    b_dict = {b:0 for b in b_list}
    G_dict = {x0:b_dict.copy() for x0 in x0_list}

    for x0 in x0_list:
        print(f"x0={x0}")
        results = []
        for i in range(m):
            x, y = x0
            while 0 < x < n and 0 < y < n:
                x, y = walk(x, y) 
            G_dict[x0][x,y] += 1
    
    with open("G.pkl", "wb") as f:
        pickle.dump(G_dict, f)

    """with open("G.pkl", "rb") as f:
        d = pickle.load(f)

    print(d)"""
    
if __name__ == "__main__":
    get_G()