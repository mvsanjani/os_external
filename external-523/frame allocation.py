# import matplotlib.pyplot as plt

# # Input
# total_frames = int(input("Enter total available frames: "))
# num_processes = int(input("Enter number of processes: "))

# process_sizes = []
# print("Enter sizes of processes:")
# for i in range(num_processes):
#     size = int(input(f"P{i+1}: "))
#     process_sizes.append(size)

# while True:
#     print("\n--- MENU ---")
#     print("1. Minimum Allocation")
#     print("2. Equal Allocation")
#     print("3. Proportional Allocation")
#     print("4. Exit")

#     choice = int(input("Enter your choice: "))

#     allocation = [0] * num_processes

#     # -------- Allocation Logic --------
#     if choice == 1:
#         allocation = [3] * num_processes

#     elif choice == 2:
#         equal = total_frames // num_processes
#         allocation = [equal] * num_processes

#     elif choice == 3:
#         total_size = sum(process_sizes)
#         for i in range(num_processes):
#             allocation[i] = (process_sizes[i] * total_frames) // total_size

#     elif choice == 4:
#         print("Exiting...")
#         break

#     else:
#         print("Invalid choice!")
#         continue

#     # -------- Console Output --------
#     print("\nAllocation Results:")
#     print("Process\tSize\tFrames Allocated")
#     for i in range(num_processes):
#         print(f"P{i+1}\t{process_sizes[i]}\t{allocation[i]}")

#     # -------- Matplotlib Visualization --------
#     fig, ax = plt.subplots()

#     x = 0
#     y = 0
#     height = 1

#     for i in range(num_processes):
#         width = allocation[i]

#         rect = plt.Rectangle(
#             (x, y),
#             width,
#             height,
#             edgecolor='black'
#         )
#         ax.add_patch(rect)

#         ax.text(
#             x + width/2,
#             y + height/2,
#             f"P{i+1}\n{allocation[i]}",
#             ha='center',
#             va='center'
#         )

#         x += width

#     ax.set_xlim(0, sum(allocation))
#     ax.set_ylim(0, 2)

#     ax.set_title("Frame Allocation")
#     ax.axis('off')

#     plt.show()

import matplotlib.pyplot as plt

# ---------------- INPUT ----------------
total_frames = int(input("Enter total available frames: "))
num_processes = int(input("Enter number of processes: "))

process_sizes = []

print("Enter sizes of processes:")

for i in range(num_processes):
    size = int(input(f"P{i+1}: "))
    process_sizes.append(size)

# ---------------- MENU LOOP ----------------
while True:

    print("\n--- MENU ---")
    print("1. Minimum Allocation")
    print("2. Equal Allocation")
    print("3. Proportional Allocation")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    allocation = [0] * num_processes

    # ---------------- MINIMUM ALLOCATION ----------------
    if choice == 1:

        minimum = 3

        # Validation
        if minimum * num_processes > total_frames:
            print("Not enough frames!")
            continue

        allocation = [minimum] * num_processes

    # ---------------- EQUAL ALLOCATION ----------------
    elif choice == 2:

        equal = total_frames // num_processes
        remaining = total_frames % num_processes

        allocation = [equal] * num_processes

        # Distribute remaining frames
        for i in range(remaining):
            allocation[i] += 1

    # ---------------- PROPORTIONAL ALLOCATION ----------------
    elif choice == 3:

        total_size = sum(process_sizes)

        allocated = 0

        # Initial proportional allocation
        for i in range(num_processes):

            allocation[i] = (process_sizes[i] * total_frames) // total_size

            allocated += allocation[i]

        # Remaining frames
        leftover = total_frames - allocated

        # Distribute leftover frames
        for i in range(leftover):
            allocation[i] += 1

    # ---------------- EXIT ----------------
    elif choice == 4:
        print("Exiting...")
        break

    # ---------------- INVALID CHOICE ----------------
    else:
        print("Invalid choice!")
        continue

    # ---------------- OUTPUT TABLE ----------------
    print("\nAllocation Results:")
    print("Process\tSize\tFrames Allocated")

    for i in range(num_processes):
        print(
            f"P{i+1}\t"
            f"{process_sizes[i]}\t"
            f"{allocation[i]}"
        )

    print("\nTotal Allocated Frames =", sum(allocation))

    # ---------------- MATPLOTLIB VISUALIZATION ----------------
    fig, ax = plt.subplots()

    x = 0
    y = 0
    height = 1

    for i in range(num_processes):

        width = allocation[i]

        # Rectangle block
        rect = plt.Rectangle(
            (x, y),
            width,
            height,
            edgecolor='black'
        )

        ax.add_patch(rect)

        # Process label
        ax.text(
            x + width / 2,
            y + height / 2,
            f"P{i+1}\n{allocation[i]}",
            ha='center',
            va='center'
        )

        # Move x position
        x += width

    # Axis limits
    ax.set_xlim(0, sum(allocation))
    ax.set_ylim(0, 2)

    # Title
    ax.set_title("Frame Allocation")

    # Hide axes
    ax.axis('off')

    # Show graph
    plt.show()