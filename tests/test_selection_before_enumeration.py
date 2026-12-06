import pytest
import yt_downloader as m

class Untouched:
    def __iter__(self):pytest.fail('invalid options must not enumerate provider streams')

@pytest.mark.parametrize('options',[{'index':0},{'index':True},{'itag':'2'},{'index':1,'itag':2}])
def test_bad_selection_precedes_provider_enumeration(options):
    with pytest.raises(ValueError):m.select_stream(Untouched(),**options)

@pytest.mark.parametrize('fn,options',[(m.filter_audio_streams,{'min_bitrate':0}),(m.filter_audio_streams,{'min_bitrate':200,'max_bitrate':100}),(m.filter_video_streams,{'min_resolution':True}),(m.filter_video_streams,{'min_resolution':1080,'max_resolution':720}),(m.filter_video_fps,{'max_fps':1001}),(m.filter_video_fps,{'min_fps':60,'max_fps':30})])
def test_bad_filter_bounds_precede_provider_enumeration(fn,options):
    with pytest.raises(ValueError):fn(Untouched(),**options)

def test_valid_default_selection_and_filters_still_materialize_generators():
    item=object()
    assert m.select_stream(iter([item])) is item
    assert m.filter_audio_streams(iter([item]))==[item]
    assert m.filter_video_streams(iter([item]))==[item]
    assert m.filter_video_fps(iter([item]))==[item]
