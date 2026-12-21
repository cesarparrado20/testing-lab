from uuid import UUID

import pytest
from hypothesis import assume, given, strategies as st

from src.idempotency import ConflictingPayment, PaymentProcessor


def test_retry_charges_once() -> None:
    processor = PaymentProcessor()
    key = UUID(int=1)
    assert processor.process(key, 30)
    assert not processor.process(key, 30)
    assert processor.charged == 30


@given(st.dictionaries(st.uuids(), st.integers(1), max_size=15), st.integers(2, 6))
def test_replaying_batch_preserves_charges(batch: dict[UUID, int], times: int) -> None:
    processor = PaymentProcessor()
    for _ in range(times):
        for key, amount in batch.items():
            processor.process(key, amount)
        assert processor.charged == sum(batch.values())
        assert processor.payments == batch


@given(st.uuids(), st.integers(1), st.integers(1))
def test_conflict_preserves_original(key: UUID, first: int, other: int) -> None:
    # Solo descartamos coincidencias. Un filtro muy selectivo agotaría el presupuesto.
    assume(first != other)
    processor = PaymentProcessor()
    processor.process(key, first)
    with pytest.raises(ConflictingPayment):
        processor.process(key, other)
    assert processor.payments == {key: first}
    assert processor.charged == first


@given(st.uuids(), st.integers(max_value=0))
def test_invalid_payment_leaves_key_available(key: UUID, amount: int) -> None:
    processor = PaymentProcessor()
    with pytest.raises(ValueError):
        processor.process(key, amount)
    assert processor.payments == {} and processor.charged == 0
    assert processor.process(key, 1)
