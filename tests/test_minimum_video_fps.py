from types import SimpleNamespace as S
import pytest
import yt_downloader as m

def test_inclusive_fps_window_excludes_unknown_and_boolean_rates():
    streams=[S(fps=v) for v in [None,True,24,30,60,120]]
    assert [x.fps for x in m.filter_video_fps(streams,60,min_fps=30)]==[30,60]
    assert m.filter_video_fps(streams)==streams

@pytest.mark.parametrize('minimum',[0,True,1001,1.5])
def test_invalid_api_minimum_rejected(minimum):
    with pytest.raises(ValueError):m.filter_video_fps([],min_fps=minimum)

@pytest.mark.parametrize('args',[['--min-fps','60','--max-fps','30'],['--min-fps','30','--audio-only']])
def test_invalid_cli_window_fails_before_provider_import(args):
    with pytest.raises(SystemExit) as exc:m.main(['unused']+args)
    assert exc.value.code==2
