import sys
from types import SimpleNamespace
import pytest
from yt_downloader import main,validate_duration

def test_duration_limit_prevents_stream_access(monkeypatch):
    monkeypatch.setitem(sys.modules,'pytube',SimpleNamespace(YouTube=lambda url:SimpleNamespace(length=120)))
    with pytest.raises(SystemExit) as exc:main(['https://example.invalid','--max-duration-seconds','60','--list'])
    assert exc.value.code==1

def test_duration_metadata_must_be_known_and_within_bound():
    validate_duration(60,60)
    for value in [None,True,0,120]:
        with pytest.raises(ValueError):validate_duration(value,60)
