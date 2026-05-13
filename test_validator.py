import os
import pytest
from validate_sequence import validate_frames

@pytest.fixture
def temp_sequence(tmp_path):
    # Setup dummy sequence 1 to 10
    # Missing 4 and 7
    # Invalid extension for 9
    valid_frames = [1, 2, 3, 5, 6, 8, 10]
    
    for i in valid_frames:
        (tmp_path / f"shot_{i:04d}.png").touch()
        
    (tmp_path / "shot_0009.jpg").touch() # Invalid extension
    (tmp_path / "random_file.txt").touch() # Completely invalid
    
    yield tmp_path
    
def test_validate_frames(temp_sequence):
    result = validate_frames(str(temp_sequence), expected_extension=".png")
    
    assert "missing_frames" in result, "Result dict must contain 'missing_frames' key"
    assert "invalid_files" in result, "Result dict must contain 'invalid_files' key"
    
    missing = sorted(result["missing_frames"])
    # 9 is technically missing as a .png, and 4, 7 are missing completely.
    assert missing == [4, 7, 9], f"Expected missing frames [4, 7, 9], got {missing}"
    
    invalid = sorted(result["invalid_files"])
    assert "shot_0009.jpg" in invalid, "Failed to identify wrong extension"
    assert "random_file.txt" in invalid, "Failed to identify completely invalid file"
