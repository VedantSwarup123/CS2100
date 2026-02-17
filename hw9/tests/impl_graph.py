import sys
sys.path.append(".")

import unittest
from src.graph import Graph, Node

class TestGraph(unittest.TestCase):

    def test_find(self):
        node1 = Node(1)
        node2 = Node(2)
        self.assertEqual(node1.find(), node1)
        self.assertEqual(node2.find(), node2)

    def test_union(self):
        node1 = Node(1)
        node2 = Node(2)
        node1.union(node2)
        self.assertEqual(node1.find(), node2.find())

    def test_iterate_over_graph(self):
        graph = Graph()
        graph.add_node(1)
        graph.add_node(2)
        graph.add_node(3)
        graph.add_edge(graph.nodes[0], graph.nodes[1], 5)
        graph.add_edge(graph.nodes[1], graph.nodes[2], 3)

        iterator = graph.get_kruskal_iterator()
        edges = list(iterator)
        self.assertEqual(len(edges), 2)

    def test_mst_no_cycles(self):
        graph = Graph()
        graph.add_node(1)
        graph.add_node(2)
        graph.add_node(3)
        graph.add_edge(graph.nodes[0], graph.nodes[1], 1)
        graph.add_edge(graph.nodes[1], graph.nodes[2], 2)
        graph.add_edge(graph.nodes[0], graph.nodes[2], 3)

        iterator = graph.get_kruskal_iterator()
        edges = list(iterator)
        self.assertEqual(len(edges), 2)

    def test_mst_modification_error(self):
        graph = Graph()
        graph.add_node(1)
        graph.add_node(2)
        graph.add_edge(graph.nodes[0], graph.nodes[1], 1)

        iterator = graph.get_kruskal_iterator()
        graph.add_node(3)

        with self.assertRaises(RuntimeError):
            next(iterator)

    def test_mst_empty_graph(self):
        graph = Graph()
        iterator = graph.get_kruskal_iterator()
        edges = list(iterator)
        self.assertEqual(len(edges), 0)
