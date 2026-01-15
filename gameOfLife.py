#!/usr/bin/env python3

import random

def random_state(w, h):
	# 1 - alive
	# 0 - dead
	matrix = []

	for i in range(w):
		row = []
		for j in range(h):
			row.append(random.randint(0, 1))
		matrix.append(row)
	return matrix

def dead_state(w, h):
	matrix = []

	for i in range(w):
		row = []
		for j in range(h):
			row.append(0)
		matrix.append(row)
	return matrix

def render(state):
	# takes a board state as 1 arguement
	renderList = []  # Hold entire render
	for row in state:  # loop through all rows in matrix
		rowStr = ""  # Easier row formatting as string
		for cell in row: # Each cell in a row
			if cell == 0:  # Dead cell
				rowStr += "   "
			else:
				rowStr += " O "
		renderList.append(rowStr)

	# Add a top and bottom
	renderList.insert(0, "-"*len(rowStr))  # Top
	renderList.append("-"*len(rowStr))  # Bottom
	for row in renderList:
		print("|" + row + "|")

def check():  # Check neighbours
	pass

def next_board_state(state):
	# Render next state, applying rules:
	# 1. Cell with 0 or 1 neighbours die, underpopulation
	# 2. Cell with 2 or 3 neighbours live, right amount pop
    # 3. Cell with 3+ neighbours die, overpopulation
    # 4. Dead cell with 3 living neighbours becomes alive, reproduction

	# Solution :
	# 1. Loop through all cells in matrix
	# 2. Create a check function, which for each cell, the function shall check the condition of
	# it's neighbours.
	# 3. With this knowledge, we build a new matrix as an update state.
	# 4. Return this new matrix as the next board state. 

	newMatrix = []  # new board state
	print(state)
	pass


w = 5
h = 5
# dead_render = dead_state(w, h)

random_render = random_state(w, h)
render(random_render)

next_board_state(random_render)
