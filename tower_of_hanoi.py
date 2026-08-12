def hanoi_solver(n):
    rods=[list(range(n, 0, -1)), [], []]
    moves=[]

    def record():
        moves.append(" ".join(str(rod) for rod in rods))

    def move_disks(count, source, target, auxillary):
        if count==0:
            return

        move_disks(count -1, source, auxillary, target)

        disk= rods[source].pop()
        rods[target].append(disk)
        record()

        move_disks(count-1, auxillary, target, source)

    record()

    move_disks(n, 0, 2, 1)

    return "\n".join(moves)
print("Tower of Hanoi - 2 Disks")
print(hanoi_solver(2))
print("Tower of Hanoi - 3 Disks")
print(hanoi_solver(3))