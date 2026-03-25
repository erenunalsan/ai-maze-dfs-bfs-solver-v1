import sys
import time
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QGridLayout
from PyQt6.QtCore import Qt, QTimer
from collections import deque

class MazeGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Maze Solver - BFS & DFS")
        
        # Hocanın istediği öncelik sırası 
        self.directions = [(-1, 0), (0, -1), (1, 0), (0, 1)] # Up, Left, Down, Right
        
        # Örnek Labirent (0: Yol, 1: Duvar) - [cite: 16, 20]
        self.maze = [
            ['0', '1', '0', '0', '0'],
            ['0', '1', '0', '1', '0'],
            ['0', '0', '0', '1', '0'],
            ['1', '1', '0', '0', '0'],
            ['0', '0', '0', '1', '0']
        ]
        self.start_pos = (0, 0) # A noktası [cite: 20]
        self.exit_pos = (4, 4)  # B noktası [cite: 20]
        
        self.init_ui()

    def init_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QVBoxLayout()

        # Bilgi Etiketi (Rota Uzunluğu için) 
        self.info_label = QLabel("Yol uzunluğu: -")
        layout.addWidget(self.info_label)

        # Labirent Izgarası
        self.grid_layout = QGridLayout()
        self.cells = {}
        for r in range(len(self.maze)):
            for c in range(len(self.maze[0])):
                cell = QLabel()
                cell.setFixedSize(40, 40)
                cell.setAlignment(Qt.AlignmentFlag.AlignCenter)
                if (r, c) == self.start_pos:
                    cell.setStyleSheet("background-color: green; border: 1px solid black;")
                    cell.setText("A")
                elif (r, c) == self.exit_pos:
                    cell.setStyleSheet("background-color: orange; border: 1px solid black;")
                    cell.setText("B")
                elif self.maze[r][c] == '1':
                    cell.setStyleSheet("background-color: black;")
                else:
                    cell.setStyleSheet("background-color: white; border: 1px solid gray;")
                
                self.grid_layout.addWidget(cell, r, c)
                self.cells[(r, c)] = cell
        
        layout.addLayout(self.grid_layout)

        # Butonlar [cite: 14]
        btn_layout = QHBoxLayout()
        self.bfs_btn = QPushButton("BFS Çalıştır")
        self.dfs_btn = QPushButton("DFS Çalıştır")
        self.bfs_btn.clicked.connect(lambda: self.visualize_solve("BFS"))
        self.dfs_btn.clicked.connect(lambda: self.visualize_solve("DFS"))
        
        btn_layout.addWidget(self.bfs_btn)
        btn_layout.addWidget(self.dfs_btn)
        layout.addLayout(btn_layout)

        main_widget.setLayout(layout)

    def visualize_solve(self, mode):
        # Önce ekranı temizle
        self.reset_maze_colors()
        
        if mode == "BFS":
            path = self.solve_bfs()
        else:
            path = self.solve_dfs()
            
        if path:
            self.info_label.setText(f"{mode} Yol Uzunluğu: {len(path)}") # 
            for pos in path:
                if pos != self.start_pos and pos != self.exit_pos:
                    self.cells[pos].setStyleSheet("background-color: yellow; border: 1px solid black;")
        else:
            self.info_label.setText("Yol bulunamadı!")

    def reset_maze_colors(self):
        for r in range(len(self.maze)):
            for c in range(len(self.maze[0])):
                if (r, c) == self.start_pos:
                    self.cells[(r, c)].setStyleSheet("background-color: green; border: 1px solid black;")
                elif (r, c) == self.exit_pos:
                    self.cells[(r, c)].setStyleSheet("background-color: orange; border: 1px solid black;")
                elif self.maze[r][c] == '0':
                    self.cells[(r, c)].setStyleSheet("background-color: white; border: 1px solid gray;")

    # --- Algoritmalar (Önceki yazdıklarımızın aynısı) ---
    def solve_bfs(self):
        queue = deque([(self.start_pos, [self.start_pos])])
        visited = {self.start_pos}
        while queue:
            (curr_r, curr_c), path = queue.popleft()
            if (curr_r, curr_c) == self.exit_pos: return path
            for dr, dc in self.directions:
                nr, nc = curr_r + dr, curr_c + dc
                if 0 <= nr < len(self.maze) and 0 <= nc < len(self.maze[0]) and \
                   self.maze[nr][nc] == '0' and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append(((nr, nc), path + [(nr, nc)]))
        return None

    def solve_dfs(self):
        stack = [(self.start_pos, [self.start_pos])]
        visited = {self.start_pos}
        while stack:
            (curr_r, curr_c), path = stack.pop()
            if (curr_r, curr_c) == self.exit_pos: return path
            for dr, dc in reversed(self.directions):
                nr, nc = curr_r + dr, curr_c + dc
                if 0 <= nr < len(self.maze) and 0 <= nc < len(self.maze[0]) and \
                   self.maze[nr][nc] == '0' and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    stack.append(((nr, nc), path + [(nr, nc)]))
        return None

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MazeGUI()
    window.show()
    sys.exit(app.exec())