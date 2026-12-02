from _tracemalloc import start
from collections import deque

import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()

        stazioni = DAO.get_all_stazioni()
        if stazioni is None:
            return
        self._id_map = {s.id: s for s in stazioni}

        tratte = DAO.get_tratte_fino_anno(year)
        if tratte is None:
            return

        # Aggiunge prima gli archi tra le due stazioni di ogni tratta trovata
        for t in tratte:
            u = self._id_map.get(t.id_stazione1)
            v = self._id_map.get(t.id_stazione2)
            # Nel grafo finiscono solo le stazioni collegate da almeno una tratta fino a quell'anno
            if u is not None and v is not None:
                self.G.add_edge(u, v)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        - Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        - Algoritmo ricorsivo DFS
        - Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.
        """
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        return a

    def get_reachable_bfs_tree(self, start):
        """Tecnica 1: visita in ampiezza tramite NetworkX bfs_tree"""
        tree = nx.bfs_tree(self.G, start)
        raggiungibili = list(tree.nodes)
        raggiungibili.remove(start)
        return raggiungibili

    def get_reachable_iterative(self, start):
        """Tecnica 2: visita iterativa con lista visitati e coda da_visitare (deque)"""
        visitati = []
        da_visitare = deque([start])

        while da_visitare:
            nodo_corrente = da_visitare.popleft()
            if nodo_corrente not in visitati:
                visitati.append(nodo_corrente)
                for vicino in self.G.neighbors(nodo_corrente):
                    if vicino not in visitati and vicino not in da_visitare:
                        da_visitare.append(vicino)

        visitati.remove(start)
        return visitati