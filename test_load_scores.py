import pytest

from load_scores import load_scores


def test_정상_파일을_읽는다():
    kept, skipped = load_scores("scores.csv")
    assert len(kept) == 5


def write_scores(tmp_path, rows="", encoding="utf-8"):
    path = tmp_path / "scores.csv"
    path.write_text("이름,점수\n" + rows, encoding=encoding)
    return path


def test_load_valid_scores(tmp_path):
    path = write_scores(
        tmp_path, " 김민수 , 85 \n이서연,92\n", encoding="utf-8-sig"
    )
    assert load_scores(path) == ([("김민수", 85), ("이서연", 92)], [])


def test_keep_duplicate_names(tmp_path):
    path = write_scores(tmp_path, "김민수,85\n김민수,92\n")
    assert load_scores(path) == ([("김민수", 85), ("김민수", 92)], [])


def test_missing_file_raises_file_not_found_error(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")


def test_header_only(tmp_path):
    path = write_scores(tmp_path)
    assert load_scores(path) == ([], [])


@pytest.mark.parametrize("score", [0, 100])
def test_accept_boundary_scores(tmp_path, score):
    path = write_scores(tmp_path, f"김민수,{score}\n")
    assert load_scores(path) == ([("김민수", score)], [])


@pytest.mark.parametrize(
    ("row", "reason"),
    [
        ("김민수", "열 개수가 2가 아님"),
        ("김민수,85,추가", "열 개수가 2가 아님"),
        ("김민수,", "점수가 비어 있음"),
        ("김민수,   ", "점수가 비어 있음"),
        ("김민수,abc", "점수가 정수가 아님"),
        ("김민수,85.5", "점수가 정수가 아님"),
        (",85", "이름이 비어 있음"),
        ("   ,85", "이름이 비어 있음"),
        ("김민수,-1", "점수가 0~100 밖"),
        ("김민수,101", "점수가 0~100 밖"),
    ],
)
def test_record_invalid_row(tmp_path, row, reason):
    path = write_scores(tmp_path, f"{row}\n")
    assert load_scores(path) == ([], [(2, row, reason)])


def test_ignore_blank_lines_and_continue_after_invalid_row(tmp_path):
    path = write_scores(tmp_path, "김민수,85\n\n이서연,abc\n박지훈,92\n")
    assert load_scores(path) == (
        [("김민수", 85), ("박지훈", 92)],
        [(4, "이서연,abc", "점수가 정수가 아님")],
    )