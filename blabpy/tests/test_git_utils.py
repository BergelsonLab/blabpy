from contextlib import redirect_stderr
from io import StringIO

from blabpy.git_utils import TqdmRemoteProgress


def test_receiving_shows_counts_and_one_percentage():
    progress = TqdmRemoteProgress()
    output = StringIO()
    with redirect_stderr(output):
        progress.update(progress.RECEIVING | progress.BEGIN, "2", "4", "12 KiB")
        line = output.getvalue().split('\r')[-1]
        progress.update(progress.RECEIVING | progress.END, 4, 4)
    assert "Receiving" in line
    assert line.count("50%") == 1
    assert "2/4" in line
    assert "12 KiB" in line
    assert "100%" in output.getvalue()


def test_unknown_total_and_following_phase():
    progress = TqdmRemoteProgress()
    output = StringIO()
    with redirect_stderr(output):
        progress.update(progress.COUNTING | progress.BEGIN, 3)
        progress.update(progress.COUNTING | progress.END, 5)
        progress.update(progress.RESOLVING | progress.BEGIN | progress.END, 1, 1)
    counting, resolving = output.getvalue().strip().split('\n')
    assert "Counting" in counting
    assert "5" in counting
    assert "%" not in counting
    assert "Resolving" in resolving
    assert "1/1" in resolving
