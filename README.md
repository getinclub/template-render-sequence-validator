# Render Frame Sequence Validator (Python)

## Objective
When a 3D render finishes, it outputs hundreds or thousands of frames. Sometimes, frames fail to render, leaving gaps in the sequence (e.g., `shot_001.png`, `shot_003.png`), or the wrong extension is used. Your task is to write a Python script that validates the sequence.

## Task
1. Write a script that scans a given directory for a rendered image sequence.
2. Identify missing frames (gaps in the numbering).
3. Identify naming convention errors (e.g., `.jpg` instead of `.png`).
4. Generate a CSV report listing the errors.

## Instructions
1. Implement your logic in `validate_sequence.py`.
2. Your function `validate_frames(directory, expected_extension=".png")` should return a dictionary with two keys:
   - `missing_frames`: A list of integer frame numbers that are missing between the lowest and highest found frame numbers.
   - `invalid_files`: A list of filenames that do not match the expected extension.
3. The autograder will create a temporary directory with a broken sequence and verify your function's output.
