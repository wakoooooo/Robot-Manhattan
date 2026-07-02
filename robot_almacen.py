import heapq
import os
import time


grid = [
    [0, 0, 0, 1, 0],
    [0, 2, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 4]
]

packages = []


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def a_star(start, end):
    rows = len(grid)
    cols = len(grid[0])
    queue = [(manhattan(start, end), 0, start, [start])]
    visited = set()

    while queue:
        f, g, current, path = heapq.heappop(queue)

        if current == end:
            return path

        if current in visited:
            continue
        visited.add(current)

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr = current[0] + dr
            nc = current[1] + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if (nr, nc) not in visited and grid[nr][nc] != 1:
                    new_g = g + 1
                    new_f = new_g + manhattan((nr, nc), end)
                    heapq.heappush(queue, (new_f, new_g, (nr, nc), path + [(nr, nc)]))

    return None


def show_grid(robot=None, carrying=False):
    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        line = ""
        for c in range(cols):
            if robot and (r, c) == robot:
                if carrying:
                    line += " @ "
                else:
                    line += " R "
            elif grid[r][c] == 1:
                line += " # "
            elif grid[r][c] == 3:
                line += " P "
            elif grid[r][c] == 4:
                line += " E "
            elif grid[r][c] == 2:
                line += " R "
            else:
                line += " . "
        print(line)
    print()


def add_package():
    print("Posiciones disponibles:")
    show_grid()
    try:
        row = int(input("Fila: "))
        col = int(input("Columna: "))
        if 0 <= row < len(grid) and 0 <= col < len(grid[0]):
            if grid[row][col] == 0:
                grid[row][col] = 3
                packages.append((row, col))
                print("Paquete agregado en (" + str(row) + "," + str(col) + ")")
            else:
                print("Posicion no disponible")
        else:
            print("Posicion fuera de rango")
    except ValueError:
        print("Ingrese numeros validos")
    input("Presione Enter...")


def show_packages():
    if not packages:
        print("No hay paquetes")
    else:
        for i, p in enumerate(packages):
            print(str(i + 1) + ". Paquete en (" + str(p[0]) + "," + str(p[1]) + ")")
    input("Presione Enter...")


def show_shelves():
    show_grid()
    print("R = Robot  P = Paquete  # = Obstaculo  E = Entrega")
    input("Presione Enter...")


def run_robot():
    if not packages:
        print("No hay paquetes para recoger")
        input("Presione Enter...")
        return

    robot = None
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 2:
                robot = (r, c)
                grid[r][c] = 0

    delivery = None
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 4:
                delivery = (r, c)

    total_steps = 0
    pending = list(packages)

    while pending:
        pending.sort(key=lambda p: manhattan(robot, p))
        target = pending[0]

        path = a_star(robot, target)
        if path is None:
            print("No se encontro camino al paquete")
            break

        for step in path[1:]:
            robot = step
            total_steps += 1
            clear()
            print("Buscando paquete...\n")
            show_grid(robot, False)
            time.sleep(0.3)

        grid[target[0]][target[1]] = 0
        pending.remove(target)

        clear()
        print("Paquete recogido en (" + str(target[0]) + "," + str(target[1]) + ")\n")
        show_grid(robot, True)
        time.sleep(1)

        path = a_star(robot, delivery)
        if path is None:
            print("No se encontro camino a la entrega")
            break

        for step in path[1:]:
            robot = step
            total_steps += 1
            clear()
            print("Llevando paquete a entrega...\n")
            show_grid(robot, True)
            time.sleep(0.3)

        clear()
        print("Paquete entregado!\n")
        show_grid(robot, False)
        time.sleep(1)

    packages.clear()
    grid[robot[0]][robot[1]] = 2

    print("Mision completada")
    print("Pasos totales: " + str(total_steps))
    input("Presione Enter...")


while True:
    clear()
    print("=== ROBOT DE ALMACEN ===")
    print("1. Agregar paquete")
    print("2. Mostrar paquetes")
    print("3. Mostrar estanterias")
    print("4. Ejecutar robot")
    print("5. Salir")
    option = input("Seleccione una opcion: ")

    if option == "1":
        add_package()
    elif option == "2":
        show_packages()
    elif option == "3":
        show_shelves()
    elif option == "4":
        run_robot()
    elif option == "5":
        break
