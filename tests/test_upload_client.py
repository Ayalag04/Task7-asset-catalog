from pathlib import Path
from unittest.mock import patch
from upload_client import upload_to_server

def test_upload_success(tmp_path):
    file_path=tmp_path/"dummy.txt"
    file_path.write_text("hello world")
    
    with patch("upload_client.requests.post") as mock_post:
        mock_post.return_value.status_code = 200
        result = upload_to_server(file_path)
        assert result is True

def test_upload_fail(tmp_path):
    file_path = tmp_path / "dummy.txt"
    file_path.write_text("hello world")
    with patch("upload_client.requests.post") as mock_post:
        mock_post.return_value.status_code = 500
        result = upload_to_server(file_path)
        assert result is False
