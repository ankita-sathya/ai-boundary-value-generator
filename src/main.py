import json

def derive_partitions(signal):
    """Derive equivalence partitions from signal min/max."""
    return [signal['min'], (signal['min'] + signal['max']) / 2, signal['max']]

def derive_boundaries(signal):
    """Derive boundary values from signal min/max."""
    return [signal['min'], signal['max']]

def generate_test_inputs(signal):
    """Generate test inputs from signal min/max."""
    partitions = derive_partitions(signal)
    boundaries = derive_boundaries(signal)
    return partitions + boundaries

def demo() -> dict:
    """Run the functions on sample data and return a JSON-serialisable dict."""
    sample_signal = {'min': 0, 'max': 100}
    test_inputs = generate_test_inputs(sample_signal)
    return {'test_inputs': test_inputs}

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
