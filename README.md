# rDn Generation

Random Delaunay Network (rDn) generator for creating triangulated networks within arbitrary polygonal domains.

## Overview

This project provides tools for generating random Delaunay networks within specified domain polygons. The generated networks consist of randomly distributed points that are connected using Delaunay triangulation, creating a planar graph structure suitable for various geometric and network analysis applications.

## Features

- **Random Point Generation**: Generate uniformly distributed points within arbitrary polygonal domains
- **Delaunay Triangulation**: Create networks based on Delaunay triangulation of the generated points
- **Geometric Utilities**: Various geometric operations including point-in-polygon testing, line intersections, and polygon operations
- **Network Analysis**: Build shortest path trees and analyze network properties
- **Visualization**: Built-in plotting capabilities using matplotlib
- **Docker Support**: Containerized environment for easy deployment

## Project Structure

```
rDn_generation/
├── python/
│   └── src/
│       ├── main.py           # Main example script
│       ├── rDn.py           # Core rDn class
│       ├── geometry_util.py  # Geometric utility functions
│       └── graph_util.py     # Graph and network utilities
└── docker/
    ├── Dockerfile           # Docker container configuration
    ├── requirements.txt     # Python dependencies
    ├── build_image.sh      # Docker build script
    └── run_container.sh    # Docker run script
```

## Installation

### Using Docker (Recommended)

1. Build the Docker image:
   ```bash
   cd docker
   ./build_image.sh
   ```

2. Run the container:
   ```bash
   ./run_container.sh
   ```

### Local Installation

1. Install Python 3.11 or later
2. Install required dependencies:
   ```bash
   pip install -r docker/requirements.txt
   ```

## Dependencies

- **numpy**: Numerical computations
- **scipy**: Scientific computing (Delaunay triangulation, ConvexHull)
- **shapely**: Geometric operations
- **matplotlib**: Visualization
- **ipython/jupyter**: Interactive development environment

## Usage

### Basic Example

```python
from rDn import rDn
import matplotlib.pyplot as plt

# Define a square domain
domain_polygon = [[0, 0], [100000, 0], [100000, 100000], [0, 100000]]

# Generate rDn with 1000 points
num_points = 1000
rdn_instance = rDn(domain_polygon, num_points, seed=42)

# Access the generated network
points = rdn_instance.points              # Point coordinates
neighbors = rdn_instance.neiList         # Adjacency list
edge_lengths = rdn_instance.nei_edge_len # Edge length information
```

### Visualization

```python
# Create visualization
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect('equal')

# Plot domain boundary
ax.plot(*zip(*(domain_polygon + [domain_polygon[0]])), 
        color='gray', linewidth=1, label='Domain')

# Plot network edges
for node, neighbors in rdn_instance.neiList.items():
    for neighbor in neighbors:
        if node < neighbor:  # Avoid duplicate edges
            p1 = rdn_instance.points[node]
            p2 = rdn_instance.points[neighbor]
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], 
                   'k-', linewidth=0.5, alpha=0.7)

plt.show()
```

## API Reference

### Core Classes

#### `rDn(domain_polygon, num_points, seed=None)`
Main class for generating random Delaunay networks.

**Parameters:**
- `domain_polygon`: List of [x, y] coordinates defining the domain boundary
- `num_points`: Number of random points to generate
- `seed`: Random seed for reproducible results (optional)

**Attributes:**
- `points`: List of generated point coordinates
- `neiList`: Dictionary mapping node indices to their neighbors
- `nei_edge_len`: Dictionary mapping node indices to edge lengths

### Utility Functions

#### Geometry Utilities (`geometry_util.py`)
- `generate_random_points()`: Generate random points within a polygon
- `inside_outside_judgement()`: Point-in-polygon testing
- `intersect_judgement()`: Line-line intersection testing
- `polygon_area()`: Calculate polygon area
- `polygon_buffering()`: Create polygon buffers

#### Graph Utilities (`graph_util.py`)
- `build_delaunay_network()`: Construct Delaunay triangulation
- `build_shortestpath_tree()`: Compute shortest path trees
- `get_shortestpath()`: Extract shortest paths
- `get_path_length()`: Calculate path lengths

## Applications

This tool is useful for:
- **Spatial Network Analysis**: Analyzing connectivity in spatial networks
- **Computational Geometry**: Testing geometric algorithms on random structures
- **Urban Planning**: Modeling infrastructure networks
- **Ecological Modeling**: Studying landscape connectivity
- **Transportation Networks**: Analyzing route efficiency

## Development

### Running Tests
```bash
cd python/src
python main.py
```

### Docker Development
The project includes a complete Docker environment for development:
- Python 3.11 base image
- Pre-configured virtual environment
- All dependencies installed
- Interactive development support

## License
This project is released under a free license. You are free to use, modify, and distribute this software for any purpose.

## Contributing
Shota TABATA

## Contact
tbtgoat.contact@gmail.com