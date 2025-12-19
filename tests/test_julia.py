import pytest

import profiling.julia_set as julia

def test_calc_pure_python_output():
    output = julia.calc_pure_python(1000, 300)
    assert sum(output) == 33219980