
import numpy as np
from scipy.spatial import Delaunay
import itertools
import heapq

def build_delaunay_network(points):
    """
    builds dictionary{point:neighbors list} and dictionary{point:list of distance between point and each neighbor}
    :param points:
    :return:
    """
    delaunay_network = Delaunay(points)

    neiList = {}
    for p in delaunay_network.simplices:
        for i, j in itertools.combinations(p, 2):
            try:
                neiList[i].add(j)
            except:
                neiList[i] = {j}
            try:
                neiList[j].add(i)
            except:
                neiList[j] = {i}

    neiList = dict(sorted(neiList.items()))
    for k in neiList.keys():
        neiList[k] = list(neiList[k])

    nei_edge_len = {}
    for i in range(len(neiList)):
        lens = []
        for j in neiList[i]:
            length = np.linalg.norm(np.array(points[i])-np.array(points[j]))   # ver.2D
            lens.append(length)
        nei_edge_len[i] = lens

    return neiList, nei_edge_len

def build_shortestpath_tree(neiList, nei_edge_len, orient, targets=None):
    """
    makes the shortest path tree whose root is orient
    :param neiList:
    :param nei_edge_len:
    :param orient:
    :param targets: set. if targets == None, get the whole shortest path tree.
    :return:
    """
    node_num = len(neiList)
    Q = []
    distance = [float("inf")] * node_num
    previous_nodes = [-1] * node_num
    distance[orient] = 0

    for i in range(node_num):
        heapq.heappush(Q, (distance[i], i))

    searched = set()

    if targets==None:
        while len(searched) != node_num:
            u = heapq.heappop(Q)
            searched.add(u[1])
            target_edge = nei_edge_len[u[1]]
            for i, length in enumerate(target_edge):
                try:
                    neiList[u[1]][i] = neiList[u[1]][i]
                except IndexError:
                    print("check ", u[1], i)
                    print(neiList[u[1]])
                    print(nei_edge_len[u[1]])
                if neiList[u[1]][i] in searched:
                    pass
                else:
                    possible_min_distance = distance[u[1]] + length
                    if possible_min_distance < distance[neiList[u[1]][i]]:
                        distance[neiList[u[1]][i]] = possible_min_distance
                        previous_nodes[neiList[u[1]][i]] = u[1]
                        heapq.heappush(Q, (distance[neiList[u[1]][i]], neiList[u[1]][i]))
    else:
        targets_done = set()
        while targets != targets_done:
            u = heapq.heappop(Q)
            searched.add(u[1])
            if u[1] in targets:
                targets_done.add(u[1])
            target_edge = nei_edge_len[u[1]]
            for i, length in enumerate(target_edge):
                if neiList[u[1]][i] in searched:
                    pass
                else:
                    possible_min_distance = distance[u[1]] + length
                    if possible_min_distance < distance[neiList[u[1]][i]]:
                        distance[neiList[u[1]][i]] = possible_min_distance
                        previous_nodes[neiList[u[1]][i]] = u[1]
                        heapq.heappush(Q, (distance[neiList[u[1]][i]], neiList[u[1]][i]))

    return previous_nodes

def get_shortestpath(shortest_path_tree, destination):
    """
    reads the shortest path tree backward
    :param shortest_path_tree:
    :param destination:
    :return:
    """
    previous_node = destination
    route = []
    while previous_node != -1:
        route.append(previous_node)
        previous_node = shortest_path_tree[previous_node]
    return route[::-1]

def get_path_length(path, neiList, nei_edge_len):
    """
    calculate the total length of the path
    :param path:
    :param neiList:
    :param nei_edge_len:
    :return:
    """
    sp_l = 0.0
    if len(path) == 1:
        sp_l = float("inf")
    else:
        for i in range(len(path)-1):
            start = path[i]
            end = path[i+1]
            l = nei_edge_len[start][neiList[start].index(end)]
            sp_l += l
    return sp_l