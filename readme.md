# AI Maze Generator & DFS Solver

This project is a visual maze generator and solver built using Python and the Pygame library. It was developed to visualize core algorithms for an Artificial Intelligence course.

In this foundational version, the **Depth-First Search (DFS)** algorithm is implemented both to randomly generate the maze structure and to find the path from the start to the finish line.

## 🚀 Features

* **Random Maze Generation:** Utilizes the *Recursive Backtracker* algorithm to carve out a unique, guaranteed-solvable maze every time the program runs.
* **Algorithm Visualization:** Step-by-step visualization of the DFS solving process, highlighting the explored path (red) and clearly demonstrating the backtracking mechanism when the algorithm hits a dead end.
* **Dynamic Cell Structure:** Built with an Object-Oriented approach where each cell independently manages its walls, visited status, and solution path states.

## 🛠️ Technologies Used

* **Language:** Python 3
* **Library:** Pygame (for GUI, rendering, and animations)

## 💻 Installation and Setup

To run this project on your local machine, follow these steps:

1. **Install Dependencies:** Ensure you have Python installed, then install the Pygame library:
   ```bash
   pip install pygame

        git clone [https://github.com/erenunalsan/ai-maze-dfs-solver.git](https://github.com/erenunalsan/ai-maze-dfs-solver.git)
        cd ai-maze-dfs-solver

        python main.py


 🧠 How It Works
        Generation Phase: Upon launching, the program starts at the top-left corner and uses DFS to randomly carve passages through a grid of cells until every cell has been visited.

        Transition: Once the maze is fully constructed, the program automatically switches to Solver mode.

        Solving Phase: The solver uses the DFS algorithm to navigate from the top-left start point to the bottom-right exit, drawing the path in real-time so you can see the search tree and backtracking logic in action.

 🎓 Academic Context
        This project was developed as a practical algorithm visualization exercise for the Artificial Intelligence course at Bialystok University of Technology"# ai-maze-dfs-bfs-solver-v1" 
"# ai-maze-dfs-bfs-solver-v1" 
