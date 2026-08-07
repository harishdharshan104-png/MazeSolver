import curses
from curses import wrapper
from queue import Queue
import time

START = "O"
END = "X"
WALL = "#"
MAZE_COLOR = 1
PATH_COLOR = 2
ANIMATION_DELAY = 0.2

maze = [
    ["#", "O", "#", "#", "#", "#", "#", "#", "#"],
    ["#", " ", " ", " ", " ", " ", " ", " ", "#"],
    ["#", " ", "#", "#", " ", "#", "#", " ", "#"],
    ["#", " ", "#", " ", " ", " ", "#", " ", "#"],
    ["#", " ", "#", " ", "#", " ", "#", " ", "#"],
    ["#", " ", "#", " ", "#", " ", "#", " ", "#"],
    ["#", " ", "#", " ", "#", " ", "#", "#", "#"],
    ["#", " ", " ", " ", " ", " ", " ", " ", "#"],
    ["#", "#", "#", "#", "#", "#", "#", "X", "#"]
]

def render_maze(maze, stdscr, path=None):

    if path is None:
        path = []

    maze_color = curses.color_pair(MAZE_COLOR)
    path_color = curses.color_pair(PATH_COLOR)

    for row_index, row in enumerate(maze):
        for col_index, cell in enumerate(row):
            if (row_index, col_index) in path:
                stdscr.addstr(row_index, col_index * 2, "X", path_color)
            else:
                stdscr.addstr(row_index, col_index * 2, cell, maze_color)


def get_symbol_position(maze, symbol):
    for row_index, row in enumerate(maze):
        for col_index, cell in enumerate(row):
            if cell == symbol:
                return row_index, col_index

    return None


def get_adjacent_cells(maze, row, col):
    neighbors = []

    if row > 0:
        neighbors.append((row - 1, col))

    if row < len(maze) - 1:
        neighbors.append((row + 1, col))

    if col > 0:
        neighbors.append((row, col - 1))

    if col < len(maze[0]) - 1:
        neighbors.append((row, col + 1))

    return neighbors


def solve_maze(maze, stdscr):
   

    start_position = get_symbol_position(maze, START)

    search_queue = Queue()
    search_queue.put((start_position, [start_position]))

    visited = {start_position}

    while not search_queue.empty():

        current_position, current_path = search_queue.get()

        row, col = current_position

        stdscr.clear()
        render_maze(maze, stdscr, current_path)
        stdscr.refresh()
        time.sleep(ANIMATION_DELAY)

        if maze[row][col] == END:
            return current_path

        for neighbor in get_adjacent_cells(maze, row, col):
            if neighbor in visited:
                continue

            next_row, next_col = neighbor

            if maze[next_row][next_col] == WALL:
                continue

            new_path = current_path + [neighbor]
            search_queue.put((neighbor, new_path))
            visited.add(neighbor)

    return None


def main(stdscr):
    curses.init_pair(MAZE_COLOR, curses.COLOR_BLUE, curses.COLOR_BLACK)
    curses.init_pair(PATH_COLOR, curses.COLOR_RED, curses.COLOR_BLACK)
    solve_maze(maze, stdscr)
    stdscr.getch()


wrapper(main)
