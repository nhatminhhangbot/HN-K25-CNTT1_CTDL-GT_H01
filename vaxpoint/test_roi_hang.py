import pytest
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("KH1")
    q.enqueue("KH2")
    q.enqueue("KH3")

    # Khách tiêm cuối ("KH3") rời hàng
    assert q.roi_hang("KH3") is True

    # Thêm 1 khách tiêm mới
    q.enqueue("KH4")

    # Kiểm tra thứ tự các khách tiêm còn lại trong hàng
    assert q.dequeue() == "KH1"
    assert q.dequeue() == "KH2"
    assert q.dequeue() == "KH4"

    with pytest.raises(IndexError):
        q.dequeue()


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    q.enqueue("KH1")
    q.enqueue("KH2")

    # Khách tiêm đầu ("KH1") rời hàng
    ket_qua = q.roi_hang("KH1")

    # Kiểm tra giá trị roi_hang trả về và khách tiêm được dequeue() tiếp theo
    assert ket_qua is True
    assert q.dequeue() == "KH2"

    with pytest.raises(IndexError):
        q.dequeue()
