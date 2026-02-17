import sys
sys.path.append(".")

import unittest
from src.station_map import StationMap

class TestStationMap(unittest.TestCase):

    def test_no_self_edges(self):
        station_map = StationMap()
        for edge in station_map.graph.edges:
            self.assertNotEqual(edge.node1, edge.node2)

    def test_no_duplicate_edges(self):
        station_map = StationMap()
        edge_pairs = set()
        for edge in station_map.graph.edges:
            pair = tuple(sorted([id(edge.node1), id(edge.node2)]))
            self.assertNotIn(pair, edge_pairs)
            edge_pairs.add(pair)

    def test_all_edges_added(self):
        station_map = StationMap()
        n = len(station_map.graph.nodes)
        expected_edges = n * (n - 1) // 2
        self.assertEqual(len(station_map.graph.edges), expected_edges)
