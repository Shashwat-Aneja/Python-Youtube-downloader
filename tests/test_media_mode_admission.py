import pytest
import yt_downloader as m

@pytest.mark.parametrize('value',['false',0,None])
def test_bad_publication_mode_fails_before_size_lookup_or_download(tmp_path,value):
    class Stream:
        @property
        def filesize(self):pytest.fail('reject before metadata network work')
        def download(self,**options):pytest.fail('reject before download')
    destination=tmp_path/'downloads'
    with pytest.raises(ValueError,match='no_overwrite'):m.download_stream(Stream(),output_dir=destination,no_overwrite=value,max_size_bytes=100)
    assert not destination.exists()

@pytest.mark.parametrize('function,keyword',[(m.list_streams,'exact_size'),(m.stream_metadata,'include_approx_size')])
def test_bad_metadata_mode_fails_before_stream_enumeration(function,keyword):
    class Streams:
        def __iter__(self):pytest.fail('reject before stream enumeration')
    with pytest.raises(ValueError,match=keyword):function(Streams(),**{keyword:'false'})
