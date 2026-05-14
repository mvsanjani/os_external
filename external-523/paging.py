# import math
# import random

# # ===== INPUT =====
# page_size = int(input("Enter page (frame) size: "))
# process_size = int(input("Enter process size: "))
# memory_size = int(input("Enter main memory size: "))

# # ===== CALCULATIONS =====
# pages = math.ceil(process_size / page_size)
# frames = memory_size // page_size

# print("\nNumber of pages:", pages)
# print("Number of frames:", frames)

# if pages > frames:
#     print("Not enough memory!")
#     exit()

# # ===== PAGE TABLE =====
# page_table = [0] * pages
# used_frames = []

# print("\nPage Table (Random Allocation):")

# for i in range(pages):
#     while True:
#         frame = random.randint(0, frames - 1)
#         if frame not in used_frames:
#             used_frames.append(frame)
#             page_table[i] = frame
#             break

#     print(f"Page {i} -> Frame {frame}")

# # ===== ADDRESS TRANSLATION =====
# print("\nByte -> (Page, Offset) -> Frame -> Physical Address:\n")

# for byte_addr in range(process_size):

#     page = byte_addr // page_size
#     offset = byte_addr % page_size

#     frame = page_table[page]

#     physical_address = frame * page_size + offset

#     # Binary formatting
#     byte_bin = format(byte_addr, '04b')
#     page_bin = format(page, '02b')
#     offset_bin = format(offset, '02b')
#     frame_bin = format(frame, '05b')
#     phys_bin = format(physical_address, '07b')

#     print(
#         f"Byte {byte_addr} ({byte_bin}) -> "
#         f"(Page {page} ({page_bin}), Offset {offset} ({offset_bin})) -> "
#         f"Frame {frame} ({frame_bin}) -> "
#         f"Physical Address {physical_address} ({phys_bin})"
#     )

import math
import random

# ===== INPUT =====
page_size = int(input("Enter page (frame) size: "))
process_size = int(input("Enter process size: "))
memory_size = int(input("Enter main memory size: "))

# ===== CALCULATIONS =====
pages = math.ceil(process_size / page_size)
frames = memory_size // page_size

print("\nNumber of pages:", pages)
print("Number of frames:", frames)

if pages > frames:
    print("Not enough memory!")
    exit()

# ===== BIT CALCULATIONS (IMPORTANT) =====
page_bits = math.ceil(math.log2(pages)) if pages > 1 else 1
offset_bits = math.ceil(math.log2(page_size)) if page_size > 1 else 1
frame_bits = math.ceil(math.log2(frames)) if frames > 1 else 1
phys_bits = frame_bits + offset_bits

# ===== PAGE TABLE =====
page_table = [0] * pages
used_frames = []

print("\nPage Table (Random Allocation):")

for i in range(pages):
    while True:
        frame = random.randint(0, frames - 1)
        if frame not in used_frames:
            used_frames.append(frame)
            page_table[i] = frame
            break

    print(f"Page {i} -> Frame {frame}")

# ===== ADDRESS TRANSLATION =====
print("\nByte -> (Page, Offset) -> Frame -> Physical Address:\n")

for byte_addr in range(process_size):

    page = byte_addr // page_size
    offset = byte_addr % page_size

    frame = page_table[page]

    physical_address = frame * page_size + offset

    # ===== DYNAMIC BINARY FORMATTING =====
    byte_bin = format(byte_addr, f'0{page_bits + offset_bits}b')
    page_bin = format(page, f'0{page_bits}b')
    offset_bin = format(offset, f'0{offset_bits}b')
    frame_bin = format(frame, f'0{frame_bits}b')
    phys_bin = format(physical_address, f'0{phys_bits}b')

    print(
        f"Byte {byte_addr} ({byte_bin}) -> "
        f"(Page {page} ({page_bin}), Offset {offset} ({offset_bin})) -> "
        f"Frame {frame} ({frame_bin}) -> "
        f"Physical Address {physical_address} ({phys_bin})"
    )