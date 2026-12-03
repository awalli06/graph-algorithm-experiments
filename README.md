# Graph Algorithm Experiments

Python graph traversals, graph-property checks, and approximation experiments for vertex cover and independent sets.

## Features

- BFS and DFS variants
- Connectivity and cycle detection
- Exact small-graph vertex cover
- Three vertex-cover approximation approaches
- Maximum independent-set and randomized graph experiments

## Run locally

```sh
python3 -m pip install -r requirements.txt
```

Import functions from `graph.py`. The `experiment1()` through `experiment6()` functions generate the original analysis plots. Exact subset enumeration is exponential: use small graph sizes.

## Status and limitations

Educational algorithms and empirical experiments. Original plots are included; benchmark timings depend on the machine and random inputs.

## Credits

Collaborative COMPSCI 2XC3 coursework by Alhan Walli and teammates, including Git author swagbit1. Original code comments are retained.
