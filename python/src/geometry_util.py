
import random

import numpy as np
from shapely.geometry.polygon import LinearRing
from scipy.spatial import ConvexHull

def intersect_judgement(line1, line2):
    """
    judge if line1 and line2 intersect or not.
    :param line1: an list of edge points
    :param line2: an list of edge points
    :return:
    """
    u1 = np.array(line1[0])
    u2 = np.array(line1[1])
    v1 = np.array(line2[0])
    v2 = np.array(line2[1])
    d1 = np.cross(u2 - u1, v1 - u1) * np.cross(u2 - u1, v2 - u1)
    d2 = np.cross(v2 - v1, u1 - v1) * np.cross(v2 - v1, u2 - v1)
    if (d1 < 0) and (d2 < 0):
        return True
    else:
        return False

def cross_point(line1, line2):
    """
    calculate the cross point of line1 and line2
    """
    if intersect_judgement(line1, line2):
        p1 = line1[0]
        p2 = line1[1]
        q1 = line2[0]
        q2 = line2[1]
        vp = np.array(p2) - np.array(p1)
        vq = np.array(q2) - np.array(q1)
        v1 = np.array(p1) - np.array(q1)
        v2 = np.array(q2) - np.array(p1)
        s1 = np.cross(vp, v1)
        s2 = np.cross(vp, v2)
        cross_coordination = vq * (s1 / (s1 + s2)) + np.array(q1)
        return cross_coordination
    else:
        return None

def inside_outside_judgement(point, polygon):
    """
    judge if point is in polygon or out of polygon. winding number algorithm.
    if on down edges, True. if on up edges, False. on this point, not robust.
    :param point: point coordination. 2D
    :param polygon: an ordered points list. 2D
    :return:
    """
    h_line = [point, [float("inf"), point[1]]]
    wn = 0
    for i in range(-1, len(polygon) - 1, 1):
        #if polygon[i + 1][1] == polygon[i][1]:
        #    print("the edge is horizontal!!")
        if polygon[i + 1][1] > polygon[i][1]:
            if polygon[i][1] == point[1] and polygon[i][0] > point[0]:
                wn += 1
            elif polygon[i + 1][1] == point[1]:
                pass
            elif intersect_judgement(h_line, [polygon[i], polygon[i + 1]]):
                wn += 1
            else:
                pass
        elif polygon[i + 1][1] < polygon[i][1]:
            if polygon[i][1] == point[1]:
                pass
            elif polygon[i + 1][1] == point[1] and polygon[i + 1][0] > point[0]:
                wn -= 1
            elif intersect_judgement(h_line, [polygon[i], polygon[i + 1]]):
                wn -= 1
            else:
                pass

    if wn == 0:
        return False
    else:
        return True

def polygon_area(polygon):
    """
    area = 0.0
    c = np.array([0.0, 0.0])

    for i in range(-1, len(polygon) - 1, 1):
        u = np.array(polygon[i])
        v = np.array(polygon[i+1])
        area += np.cross(u, v)
    area = abs(area)/2
    return area
    """
    sum_parallelogram = sum([np.cross(np.array(polygon[i]), np.array(polygon[i+1])) for i in range(-1, len(polygon) - 1, 1)])
    return abs(sum_parallelogram)/2

def check_ccw(polygon):
    """ check if the order of vertices on the polygon is counter-clockwise or not """
    sum_parallelogram = sum([np.cross(np.array(polygon[i]), np.array(polygon[i+1])) for i in range(-1, len(polygon) - 1, 1)])
    if sum_parallelogram > 0:
        return True
    else:
        return False

def polygon_buffering(polygon, buffer, resolution=4, cap_style=1, join_style=1, mitre_limit=1):
    """ take a buffer of a polygon """
    """
    resolution is the approximation level of the circle
    corners are rounded
    https://shapely.readthedocs.io/en/latest/manual.html#geometric-objects
    """
    polyline = LinearRing(polygon)
    return list(polyline.buffer(buffer, resolution=resolution, cap_style=cap_style, join_style=join_style, mitre_limit=mitre_limit).exterior.coords)

def point_rotation(point, center, rad):
    """
    param point: list, x-y coordination
    param center: list, x-y coordination, rotation center
    param rad: float, rotation radian
    """
    direction_vector = np.array(point) - np.array(center)

    rotation_matrix = np.array([[np.cos(rad), -np.sin(rad)], [np.sin(rad), np.cos(rad)]])

    rotated_vector = np.dot(rotation_matrix, direction_vector)

    return list(rotated_vector + np.array(center))

def point_reflection(point, x):
    """
    param point: list, x-y coordination
    param x: float, reflection axis
    """
    return [2*x - point[0], point[1]]

def generate_random_points(domain_polygon, p_num, seed=None):
    """
    this make the co-ordinations list of points which are in the polygon.
    :param domain_polygon: domain area. list of ordered points. 2D
    :param p_num: the number of all points. int
    :param seed: random seed. int
    :return: list of points. 2D
    """
    random.seed(seed)
    
    # convex hull
    conv = ConvexHull(domain_polygon)
    v_dict = conv.points
    convex_hull = v_dict[conv.vertices]

    # bounding box
    maxx = max([p[0] for p in domain_polygon])
    maxy = max([p[1] for p in domain_polygon])
    minx = min([p[0] for p in domain_polygon])
    miny = min([p[1] for p in domain_polygon])

    p_2D = []
    p_list_2D = []
    cnt = 0
    while cnt < p_num:
        print(f"generating point: {cnt+1} / {p_num}", end="\r")
        p_2D.append(random.random() * (maxx - minx) + minx)  # x coordination
        p_2D.append(random.random() * (maxy - miny) + miny)  # y coordination

        if inside_outside_judgement(p_2D, convex_hull):
            p_list_2D.append(p_2D)
            cnt += 1
        p_2D = []
        
    print()
        
    return p_list_2D