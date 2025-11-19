
import geometry_util
import graph_util

class rDn:
    def __init__(self, domain_polygon, num_points, seed=None):
        """
        generate a random Delaunay network in the given domain polygon.
        :param domain_polygon: an ordered points list. 2D
        :param num_points: number of points to be generated inside the domain polygon
        """
        self.domain = domain_polygon
        self.num_points = num_points
        
        self.points = geometry_util.generate_random_points(domain_polygon, num_points, seed)
        self.neiList, \
        self.nei_edge_len = graph_util.build_delaunay_network(self.points)