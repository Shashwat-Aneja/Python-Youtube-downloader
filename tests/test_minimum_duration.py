import sys
from types import SimpleNamespace
import pytest
import yt_downloader as m

@pytest.mark.parametrize('duration',[10,None,True])
def test_short_or_unknown_duration_fails_before_stream_access(monkeypatch,duration):
    class Video:
        length=duration
        @property
        def streams(self):raise AssertionError('stream access must follow admission')
    monkeypatch.setitem(sys.modules,'pytube',SimpleNamespace(YouTube=lambda _:Video()))
    with pytest.raises(SystemExit) as exc:m.main(['unused','--min-duration-seconds','60','--json-streams'])
    assert exc.value.code==1

@pytest.mark.parametrize('bounds',[['--min-duration-seconds','0'],['--min-duration-seconds','61','--max-duration-seconds','60']])
def test_invalid_window_rejected_before_provider_import(bounds):
    with pytest.raises(SystemExit) as exc:m.main(['unused']+bounds)
    assert exc.value.code==2

def test_inclusive_duration_bounds_reach_stream_discovery(monkeypatch,capsys):
    class Stop(Exception):pass
    class Video:
        length=60
        @property
        def streams(self):raise Stop('admitted')
    monkeypatch.setitem(sys.modules,'pytube',SimpleNamespace(YouTube=lambda _:Video()))
    with pytest.raises(SystemExit):m.main(['unused','--min-duration-seconds','60','--max-duration-seconds','60','--json-streams'])
    assert 'admitted' in capsys.readouterr().err
