<<<<<<< HEAD
# -*- coding: utf-8 -*-
  # mapa.py — os DADOS do problema (Fase 1)
  #
  # Mapa rodoviário da Romênia (Figura 3.2 do Russell & Norvig) e a heurística
  # h(n) = distância em linha reta até Bucareste (Figura 3.22).
  # Este arquivo só guarda dados: ele não imprime nada quando é executado.
  # Os outros arquivos do projeto fazem "from mapa import ..." para usá-los.
 
  # PASSO 1: o mapa como um dicionário 
 # Chave = nome da cidade (texto)
 # Valor = lista de tuplas (vizinho, custo da estrada em km)


mapa_romenia = {
 'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
 'Zerind': [('Arad', 75), ('Oradea', 71)],
 'Oradea': [('Zerind', 71), ('Sibiu', 151)],
 'Sibiu': [('Arad', 140), ('Oradea', 151), ('Fagaras', 99),
 ('Rimnicu Vilcea', 80)],
 'Timisoara': [('Arad', 118), ('Lugoj', 111)],
 'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
 'Mehadia': [('Lugoj', 70), ('Drobeta', 75)],
 'Drobeta': [('Mehadia', 75), ('Craiova', 120)],
 'Craiova': [('Drobeta', 120), ('Rimnicu Vilcea', 146), ('Pitesti', 138)],
 'Rimnicu Vilcea': [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],
 'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],
 'Pitesti': [('Rimnicu Vilcea', 97), ('Craiova', 138), ('Bucharest', 101)],
 'Bucharest': [('Fagaras', 211), ('Pitesti', 101), ('Giurgiu', 90),
 ('Urziceni', 85)],
 'Giurgiu': [('Bucharest', 90)],
 'Urziceni': [('Bucharest', 85), ('Vaslui', 142), ('Hirsova', 98)],
 'Hirsova': [('Urziceni', 98), ('Eforie', 86)],
 'Eforie': [('Hirsova', 86)],
 'Vaslui': [('Urziceni', 142), ('Iasi', 92)],
 'Iasi': [('Vaslui', 92), ('Neamt', 87)],
 'Neamt': [('Iasi', 87)],
 }

# PASSO 2: a heurística como outro dicionário 
 # Chave = cidade, Valor = distância em linha reta (km) daquela cidade até Bucareste
heuristica_bucareste = {
 'Arad': 366, 'Bucharest': 0, 'Craiova': 160, 'Drobeta': 242, 'Eforie': 161,
 'Fagaras': 176, 'Giurgiu': 77, 'Hirsova': 151, 'Iasi': 226, 'Lugoj': 244,
 'Mehadia': 241, 'Neamt': 234, 'Oradea': 380, 'Pitesti': 100,
 'Rimnicu Vilcea': 193, 'Sibiu': 253, 'Timisoara': 329, 'Urziceni': 80,
 'Vaslui': 199, 'Zerind': 374,
 }

=======
{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyMO65eYiZUta5WaEzpRGQH7",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/aninha010101/astar-romenia/blob/main/mapa.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 4,
      "metadata": {
        "id": "3yzsoIepA63l"
      },
      "outputs": [],
      "source": [
        "# -*- coding: utf-8 -*-\n",
        "# mapa.py — os DADOS do problema (Fase 1)\n",
        "#\n",
        "# Mapa rodoviário da Romênia (Figura 3.2 do Russell & Norvig) e a heurística\n",
        "# h(n) = distância em linha reta até Bucareste (Figura 3.22).\n",
        "# Este arquivo só guarda dados: ele não imprime nada quando é executado.\n",
        "# Os outros arquivos do projeto fazem \"from mapa import ...\" para usá-los.\n",
        "# ----- PASSO 1: o mapa como um dicionário -----\n",
        "# Chave = nome da cidade (texto)\n",
        "# Valor = lista de tuplas (vizinho, custo da estrada em km)\n",
        "\n",
        "mapa_romenia = {\n",
        "'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],\n",
        "'Zerind': [('Arad', 75), ('Oradea', 71)],\n",
        "'Oradea': [('Zerind', 71), ('Sibiu', 151)],\n",
        "'Sibiu': [('Arad', 140), ('Oradea', 151), ('Fagaras', 99),\n",
        "('Rimnicu Vilcea', 80)],\n",
        "'Timisoara': [('Arad', 118), ('Lugoj', 111)],\n",
        "'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],\n",
        "'Mehadia': [('Lugoj', 70), ('Drobeta', 75)],\n",
        "'Drobeta': [('Mehadia', 75), ('Craiova', 120)],\n",
        "'Craiova': [('Drobeta', 120), ('Rimnicu Vilcea', 146), ('Pitesti', 138)],\n",
        "'Rimnicu Vilcea': [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],\n",
        "'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],\n",
        "'Pitesti': [('Rimnicu Vilcea', 97), ('Craiova', 138), ('Bucharest', 101)],\n",
        "'Bucharest': [('Fagaras', 211), ('Pitesti', 101), ('Giurgiu', 90),\n",
        "('Urziceni', 85)],\n",
        "'Giurgiu': [('Bucharest', 90)],\n",
        "'Urziceni': [('Bucharest', 85), ('Vaslui', 142), ('Hirsova', 98)],\n",
        "'Hirsova': [('Urziceni', 98), ('Eforie', 86)],\n",
        "'Eforie': [('Hirsova', 86)],\n",
        "'Vaslui': [('Urziceni', 142), ('Iasi', 92)],\n",
        "'Iasi': [('Vaslui', 92), ('Neamt', 87)],\n",
        "'Neamt': [('Iasi', 87)],\n",
        "}\n",
        "\n",
        "# ----- PASSO 2: a heurística como outro dicionário -----\n",
        "# Chave = cidade, Valor = distância em linha reta (km) daquela cidade até Bucareste\n",
        "heuristica_bucareste = {\n",
        "'Arad': 366, 'Bucharest': 0, 'Craiova': 160, 'Drobeta': 242, 'Eforie': 161,\n",
        "'Fagaras': 176, 'Giurgiu': 77, 'Hirsova': 151, 'Iasi': 226, 'Lugoj': 244,\n",
        "'Mehadia': 241, 'Neamt': 234, 'Oradea': 380, 'Pitesti': 100,\n",
        "'Rimnicu Vilcea': 193, 'Sibiu': 253, 'Timisoara': 329, 'Urziceni': 80,\n",
        "'Vaslui': 199, 'Zerind': 374,\n",
        "}\n"
      ]
    }
  ]
}
>>>>>>> 568474d66986eeefbc71aa93c5b624a053c1fb8c
