
import pytest
import os
from pathlib import Path
from generation.providers.ffmpeg_titlecard import FFmpegTitleCardProvider
from generation.models import GenerationRequest

def test_ffmpeg_titlecard_generation():
    provider = FFmpegTitleCardProvider()
    req = GenerationRequest(
        prompt="Test Generation",
        duration=1,
        aspect_ratio="1:1"
    )
    output_dir = Path("/tmp/pytest_ffmpeg_out")
    success, result = provider.submit(req, output_dir)
    
    assert success is True
    assert os.path.exists(result)
    # Clean up
    os.remove(result)
    # We can't easily remove the dir if it has other things, but we'll try
    # os.rmdir(output_dir) 

def test_ffmpeg_titlecard_rce_prevention():
    provider = FFmpegTitleCardProvider()
    marker_file = "/tmp/pytest_rce_marker"
    if os.path.exists(marker_file):
        os.remove(marker_file)
        
    # Payload that would have worked with shell=True
    req = GenerationRequest(
        prompt=f"$(touch {marker_file})",
        duration=1,
        aspect_ratio="1:1"
    )
    output_dir = Path("/tmp/pytest_ffmpeg_rce")
    
    provider.submit(req, output_dir)
    
    assert not os.path.exists(marker_file), "RCE vulnerability still present: marker file created!"

if __name__ == '__main__':
    # This allows running it directly as well
    import pytest
    pytest.main([__file__])
