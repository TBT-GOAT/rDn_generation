
import matplotlib.pyplot as plt

from rDn import rDn

if __name__ == "__main__":
    # example usage
    domain_polygon = [[0, 0], [100000, 0], [100000, 100000], [0, 100000]]
    num_points = 1000
    rDn_instance = rDn(domain_polygon, num_points, seed=42)
    
    # visualize the generated rDn
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111)
    ax.set_aspect('equal')
    
    # plot domain polygon
    ax.plot(*zip(*(domain_polygon + [domain_polygon[0]])), color='gray', linewidth=1)
    
    # plot edges
    edges = []
    for k, v in rDn_instance.neiList.items():
        for nei in v:
            if {k, nei} not in edges:
                edges.append({k, nei})
    
    edge_cnt = 0
    for edge in edges:
        print(f"drawing edge: {edge_cnt+1} / {len(edges)}", end="\r")
        _edge = list(edge)
        p1 = rDn_instance.points[_edge[0]]
        p2 = rDn_instance.points[_edge[1]]
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='k', linewidth=0.5)
        
        edge_cnt += 1
        
    print()
        
    plt.show()