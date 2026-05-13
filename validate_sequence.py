import os

def validate_frames(directory: str, expected_extension: str = ".png") -> dict:
    """
    Scans the directory for image sequences (e.g. shot_0001.png)
    Returns a dictionary:
    {
        "missing_frames": [2, 4, 5], # list of integers
        "invalid_files": ["shot_0003.jpg"] # list of strings
    }
    Assume the expected format is name_number.extension.
    """
    # TODO: Implement sequence validation logic
    return {
        "missing_frames": [],
        "invalid_files": []
    }

if __name__ == "__main__":
    print("Run pytest to test your logic!")
