# # Banker's Algorithm in Python

# n = int(input("Enter number of processes: "))
# m = int(input("Enter number of resource types: "))

# allocation = []
# max_matrix = []
# need = [[0]*m for _ in range(n)]

# total = [0]*m
# available = [0]*m

# # Allocation Matrix Input
# print("\nEnter Allocation Matrix:")
# for i in range(n):
#     row = list(map(int, input(f"Process P{i}: ").split()))
#     allocation.append(row)

# # Max Matrix Input
# print("\nEnter Max Matrix:")
# for i in range(n):
#     row = list(map(int, input(f"Process P{i}: ").split()))
#     max_matrix.append(row)

# # Total Resources Input
# print("\nEnter Total Instances of each Resource:")
# for j in range(m):
#     total[j] = int(input(f"Resource R{j}: "))

# # Calculate Available = Total - Allocated
# for j in range(m):
#     sum_alloc = 0
#     for i in range(n):
#         sum_alloc += allocation[i][j]
#     available[j] = total[j] - sum_alloc

# # Display Available
# print("\nAvailable Resources:")
# print(*available)

# # Calculate Need = Max - Allocation
# for i in range(n):
#     for j in range(m):
#         need[i][j] = max_matrix[i][j] - allocation[i][j]

# # Display Need Matrix
# print("\nNeed Matrix:")
# for i in range(n):
#     print(f"P{i}:", *need[i])

# # Safety Algorithm
# finish = [False] * n
# safe_sequence = []
# work = available.copy()

# count = 0

# while count < n:
#     found = False

#     for i in range(n):
#         if not finish[i]:
#             for j in range(m):
#                 if need[i][j] > work[j]:
#                     break
#             else:
#                 # Process can execute
#                 for k in range(m):
#                     work[k] += allocation[i][k]

#                 safe_sequence.append(i)
#                 finish[i] = True
#                 count += 1
#                 found = True

#     if not found:
#         print("\nSystem is NOT in a safe state (Deadlock possible).")
#         exit()

# # Safe State
# print("\nSystem is in a SAFE state.")
# print("Safe Sequence:", " -> ".join(f"P{i}" for i in safe_sequence))






# Banker's Algorithm in Python

n = int(input("Enter number of processes: "))
m = int(input("Enter number of resource types: "))

allocation = []
max_matrix = []
need = [[0] * m for _ in range(n)]

total = [0] * m
available = [0] * m

# -------------------------------
# TOTAL RESOURCES INPUT
# -------------------------------
print("\nEnter Total Instances of each Resource:")

for j in range(m):
    total[j] = int(input(f"Resource R{j}: "))

# -------------------------------
# MAX MATRIX INPUT
# -------------------------------
print("\nEnter Max Matrix:")

for i in range(n):

    row = list(map(int, input(f"Process P{i}: ").split()))

    # Validation: Max <= Total
    for j in range(m):
        if row[j] > total[j]:
            print(f"ERROR: Max demand of P{i} exceeds total resources.")
            exit()

    max_matrix.append(row)

# -------------------------------
# ALLOCATION MATRIX INPUT
# -------------------------------
print("\nEnter Allocation Matrix:")

for i in range(n):

    row = list(map(int, input(f"Process P{i}: ").split()))

    # Validation: Allocation <= Max
    for j in range(m):
        if row[j] > max_matrix[i][j]:
            print(f"ERROR: Allocation of P{i} exceeds its maximum demand.")
            exit()

    allocation.append(row)

# -------------------------------
# CALCULATE NEED MATRIX
# -------------------------------
for i in range(n):
    for j in range(m):
        need[i][j] = max_matrix[i][j] - allocation[i][j]

# -------------------------------
# CALCULATE AVAILABLE
# -------------------------------
allocated_sum = [0] * m

for j in range(m):

    for i in range(n):
        allocated_sum[j] += allocation[i][j]

    # Validation: Allocated <= Total
    if allocated_sum[j] > total[j]:
        print("ERROR: Allocated resources exceed total system resources.")
        exit()

    available[j] = total[j] - allocated_sum[j]

# -------------------------------
# DISPLAY AVAILABLE
# -------------------------------
print("\nAvailable Resources:")
print(*available)

# -------------------------------
# DISPLAY NEED MATRIX
# -------------------------------
print("\nNeed Matrix:")

for i in range(n):
    print(f"P{i}:", *need[i])

# -------------------------------
# SAFETY ALGORITHM
# -------------------------------
finish = [False] * n
safe_sequence = []

work = available.copy()

print("\nInitial WORK:")
print(*work)

step = 1

while True:

    found = False

    for i in range(n):

        if not finish[i]:

            # Check if process can execute
            can_execute = True

            for j in range(m):
                if need[i][j] > work[j]:
                    can_execute = False
                    break

            if can_execute:

                print(f"\nStep {step}: Process P{i} executes")

                print("WORK before:", *work)

                # Release allocated resources
                for j in range(m):
                    work[j] += allocation[i][j]

                print("WORK after :", *work)

                finish[i] = True
                safe_sequence.append(i)

                found = True
                step += 1

    if not found:
        break

# -------------------------------
# SAFE STATE CHECK
# -------------------------------
safe = True

for f in finish:
    if not f:
        safe = False
        break

if safe:

    print("\nSYSTEM IS IN SAFE STATE")

    print("Safe Sequence:")

    print(" -> ".join(f"P{i}" for i in safe_sequence))

else:

    print("\nSYSTEM IS NOT IN SAFE STATE")