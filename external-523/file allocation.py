# -------- FILE ALLOCATION IN PYTHON --------

# INPUT
n = int(input("Enter number of disk blocks: "))

disk = []
print("\nDisk Status (0 = Free, 1 = Occupied):")
for i in range(n):
    disk.append(int(input()))

# -------- FILE INPUT --------
f = int(input("\nEnter number of files: "))

files = []
print("\nGenerated Files (size in blocks):")
for i in range(f):
    size = int(input(f"F{i+1}: "))
    files.append(size)

# -------- MENU --------
print("\nSelect Allocation Method:")
print("1. Sequential")
print("2. Linked")
print("3. Indexed")

choice = int(input("Enter choice: "))


# ================= SEQUENTIAL =================
def sequential(disk, files):
    for i in range(len(files)):

        size = files[i]
        allocated = False

        for j in range(len(disk) - size + 1):

            free = True

            for k in range(j, j + size): 
                if disk[k] == 1:
                    free = False
                    break

            if free:
                print(f"F{i+1} allocated: Blocks {j} to {j + size - 1}")

                for k in range(j, j + size):
                    disk[k] = 1

                allocated = True
                break

        if not allocated:
            print(f"F{i+1} allocation FAILED (no contiguous space)")


# ================= LINKED =================
def linked(disk, files):
    for i in range(len(files)):

        size = files[i]
        free = []

        for j in range(len(disk)):
            if disk[j] == 0:
                free.append(j)

        if len(free) < size:
            print(f"F{i+1} allocation FAILED (not enough space)")
            continue

        print(f"F{i+1} allocated: ", end="")

        for j in range(size):
            block = free[j]
            disk[block] = 1
            print(block, end="")

            if j != size - 1:
                print(" -> ", end="")

        print(" -> NULL")


# ================= INDEXED =================
def indexed(disk, files):
    for i in range(len(files)):

        size = files[i]
        free = []

        for j in range(len(disk)):
            if disk[j] == 0:
                free.append(j)

        # Need 1 extra block for index
        if len(free) < size + 1:
            print(f"F{i+1} allocation FAILED (not enough space)")
            continue

        index_block = free[0]
        disk[index_block] = 1

        print(f"F{i+1} allocated: Index {index_block} -> ", end="")

        for j in range(1, size + 1):
            block = free[j]
            disk[block] = 1
            print(block, end=" ")

        print()


# -------- EXECUTION --------
if choice == 1:
    print("\n--- Sequential Allocation ---")
    sequential(disk, files)

elif choice == 2:
    print("\n--- Linked Allocation ---")
    linked(disk, files)

elif choice == 3:
    print("\n--- Indexed Allocation ---")
    indexed(disk, files)

else:
    print("Invalid choice")


# -------- FINAL DISK --------
print("\nDisk Status (0 = Free, 1 = Occupied):")
for i in disk:
    print(i, end=" ")