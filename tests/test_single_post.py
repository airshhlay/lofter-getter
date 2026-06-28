"""Offline test for single-post -> EPUB (network mocked).

Proves the extension to `save_single_post` produces a numbered markdown file and
a real .epub under <save_path>/<title>/, reusing the collection epub builder.
Run from the repo root:  python -m pytest tests/
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from utils import save_content  # noqa: E402

FAKE_RESPONSE = {
    "posts": [
        {
            "post": {
                "title": "Test Post",
                "content": "<p>hello</p>line1\nline2",
                "type": 1,
                "tagList": ["alpha", "beta"],
                "blogPageUrl": "https://blog.lofter.com/post/abc",
            }
        }
    ]
}


def test_single_post_generates_epub(tmp_path, monkeypatch):
    monkeypatch.setattr(save_content, "get_post", lambda blog_id, post_id: FAKE_RESPONSE)

    out_dir = save_content.save_single_post(
        123, 456, str(tmp_path), save_img=False, create_epub=True
    )

    out = Path(out_dir)
    assert (out / "1-Test Post.md").exists(), "expected numbered markdown"
    epubs = list(out.glob("*.epub"))
    assert epubs, "expected an .epub to be produced"


def test_single_post_honours_save_path(tmp_path, monkeypatch):
    monkeypatch.setattr(save_content, "get_post", lambda blog_id, post_id: FAKE_RESPONSE)

    out_dir = save_content.save_single_post(123, 456, str(tmp_path), save_img=False)

    # Must live under the passed save_path, not the old hardcoded ./results.
    assert str(tmp_path) in out_dir
