import numpy as np
import pytest
from metric import Metric

def test_same():
    """Расстояние от вектора до самого себя должно быть 0."""
    v = np.array([3.0, -1.5, 4.0])
    assert Metric.euclidean(v, v) == 0.0

def test_diff_len():
    """Векторы разной длины -> ValueError."""
    with pytest.raises(ValueError):
        Metric.euclidean(np.array([2.0, 7.0]), np.array([2.0, 7.0, 9.0]))

def test_empty():
    """Пустой массив -> ValueError."""
    with pytest.raises(ValueError):
        Metric.norm_l1(np.array([]))

def test_nan():
    """NaN в координатах -> ValueError."""
    with pytest.raises(ValueError):
        Metric.norm_l1(np.array([5.0, np.nan, -2.0]))

def test_zero_cosine():
    """Нулевой вектор в косинусном расстоянии -> ValueError."""
    with pytest.raises(ValueError):
        Metric.cosine(np.zeros(3), np.array([0.5, -4.0, 6.0]))

def test_bad_p():
    """p = 0.5 < 1 в расстоянии Минковского -> ValueError."""
    with pytest.raises(ValueError):
        Metric.minkowski(np.array([3.0, 1.0]), np.array([0.0, 2.0]), p=0.5)