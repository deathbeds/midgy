import pygments.formatters
import pytest

from midgy.language.python import Python


@pytest.mark.parametrize("ending", ["", "\n"])
def test_unclosed_python_fence_keeps_last_line(ending):
    source = "```python\nx = 1\ny = 2" + ending
    assert Python().render(source) == "# " + source


def test_unclosed_fence_uses_last_line_for_dedent():
    source = "```python\n    # comment\ny = 2\n"
    assert Python().render(source) == "# " + source


def test_empty_unclosed_fence_has_no_synthetic_line():
    assert Python().render("```python\n") == "# ```python\n"


def test_closed_fence_still_comments_out_closer():
    source = "```python\nx = 1\n````\n"
    assert Python().render(source) == "# ```python\nx = 1\n# ````\n"
