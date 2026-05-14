# Page Replacement Algorithms (Simple Console Version)

FRAMES = int(input("Enter number of frames: "))
n = int(input("Enter number of pages in reference string: "))

reference_string = []
print("Enter reference string:")
for i in range(n):
    reference_string.append(int(input(f"Page {i+1}: ")))


# ---------------- FIFO ----------------
def fifo(ref):
    frames = [-1] * FRAMES
    queue = 0
    faults = 0
    frame_states = []
    status = []

    for page in ref:
        if page in frames:
            status.append("H")
        else:
            status.append("M")
            faults += 1
            frames[queue] = page
            queue = (queue + 1) % FRAMES

        frame_states.append(frames.copy())

    return frame_states, status, faults


# ---------------- LRU ----------------
def lru(ref):
    frames = [-1] * FRAMES
    recent = {}
    faults = 0
    frame_states = []
    status = []

    for i, page in enumerate(ref):
        if page in frames:
            status.append("H")
        else:
            status.append("M")
            faults += 1

            if -1 in frames:
                frames[frames.index(-1)] = page
            else:
                lru_page = min(frames, key=lambda p: recent.get(p, -1))
                frames[frames.index(lru_page)] = page

        recent[page] = i
        frame_states.append(frames.copy())

    return frame_states, status, faults


# ---------------- OPTIMAL ----------------
def optimal(ref):
    frames = [-1] * FRAMES
    faults = 0
    frame_states = []
    status = []

    for i in range(len(ref)):
        page = ref[i]

        if page in frames:
            status.append("H")
        else:
            status.append("M")
            faults += 1

            if -1 in frames:
                frames[frames.index(-1)] = page
            else:
                future = ref[i+1:]
                replace_index = 0
                farthest = -1

                for j in range(FRAMES):
                    if frames[j] not in future:
                        replace_index = j
                        break
                    else:
                        dist = future.index(frames[j])
                        if dist > farthest:
                            farthest = dist
                            replace_index = j

                frames[replace_index] = page

        frame_states.append(frames.copy())

    return frame_states, status, faults


# ---------------- PRINT TABLE ----------------
def print_table(ref, frames, status, name, faults):
    print("\n", name)
    print("-" * 60)

    print("Ref String : ", end="")
    for p in ref:
        print(p, end=" ")
    print("\n")

    for i in range(FRAMES):
        print(f"Frame {i+1} : ", end="")
        for f in frames:
            print(f[i] if f[i] != -1 else "-", end=" ")
        print()

    print("\nStatus  : ", end="")
    for s in status:
        print(s, end=" ")

    print(f"\n\nTotal Page Faults = {faults}")
    print("-" * 60)


# ---------------- MAIN MENU ----------------
while True:
    print("\n1. FIFO")
    print("2. LRU")
    print("3. Optimal")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        f, s, faults = fifo(reference_string)
        print_table(reference_string, f, s, "FIFO Page Replacement", faults)

    elif choice == 2:
        f, s, faults = lru(reference_string)
        print_table(reference_string, f, s, "LRU Page Replacement", faults)

    elif choice == 3:
        f, s, faults = optimal(reference_string)
        print_table(reference_string, f, s, "Optimal Page Replacement", faults)

    elif choice == 4:
        print("Exit")
        break

    else:
        print("Invalid choice")