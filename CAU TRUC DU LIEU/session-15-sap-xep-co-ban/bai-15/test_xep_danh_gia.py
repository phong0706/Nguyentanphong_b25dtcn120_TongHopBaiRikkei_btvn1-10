from xep_danh_gia import sort_reviews


def test_da_xep_san():
    data = [("DG1", 5), ("DG2", 4), ("DG3", 3)]
    assert sort_reviews(data) == [("DG1", 5), ("DG2", 4), ("DG3", 3)]


def test_chen_vao_giua():
    data = [("DG1", 5), ("DG2", 3), ("DG3", 4)]
    assert sort_reviews(data) == [("DG1", 5), ("DG3", 4), ("DG2", 3)]


def test_mot_danh_gia():
    assert sort_reviews([("DG1", 2)]) == [("DG1", 2)]
