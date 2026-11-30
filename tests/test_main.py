from src.main import derive_partitions, derive_boundaries, generate_test_inputs, demo

def test_derive_partitions():
    assert derive_partitions({'min': 0, 'max': 100}) == [0, 50.0, 100]

def test_derive_boundaries():
    assert derive_boundaries({'min': 0, 'max': 100}) == [0, 100]

def test_generate_test_inputs():
    assert generate_test_inputs({'min': 0, 'max': 100}) == [0, 50.0, 100, 0, 100]

def test_demo():
    assert demo() == {'test_inputs': [0, 50.0, 100, 0, 100]}
