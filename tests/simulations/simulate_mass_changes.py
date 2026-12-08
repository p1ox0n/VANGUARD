"""HARMLESS simulation: edits many dummy files in a throwaway test folder.
Run only in a VM or on test files. Never point this at real data."""
import os
import tempfile

folder = os.path.join(tempfile.gettempdir(), "vanguard-sim")
os.makedirs(folder, exist_ok=True)

for i in range(50):
    path = os.path.join(folder, f"dummy_{i}.txt")
    with open(path, "w") as f:
        f.write(f"dummy content {i}\n")

print(f"Created and modified 50 dummy files in {folder}")
