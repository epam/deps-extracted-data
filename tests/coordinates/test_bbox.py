import pytest
from pydantic import ValidationError

from deps_extracted_data.serializers import SerializedBbox


def test_bbox(float_coordinates, test_bbox):
    x, y, w, h = float_coordinates

    assert x == test_bbox.x
    assert y == test_bbox.y
    assert w == test_bbox.w
    assert h == test_bbox.h


@pytest.mark.parametrize("edge", [0.0, 1.0])
def test_bbox_edges(edge):
    kwargs = dict(x=edge, y=0.0, w=0.0, h=1.0 - edge)
    bbox = SerializedBbox(**kwargs)
    assert bbox.x == edge


@pytest.mark.parametrize(
    "field, bad_value",
    [
        ("x", -0.01),
        ("y", -0.5),
        ("w", -0.001),
        ("h", -1.0),
        ("x", 1.01),
        ("y", 1.1),
        ("w", 2.0),
        ("h", 1.0001),
    ],
)
def test_bbox_range_violation(field, bad_value):
    kwargs = dict(x=0.1, y=0.1, w=0.2, h=0.2)
    kwargs[field] = bad_value
    with pytest.raises(ValidationError):
        SerializedBbox(**kwargs)


@pytest.mark.parametrize(
    "kwargs",
    [
        dict(x=0.9, w=0.2),
        dict(y=0.95, h=0.1),
        dict(x=0.999, w=0.002),
        dict(y=0.6, h=0.41),
    ],
)
def test_bbox_extent_violation(kwargs):
    base = dict(x=0.1, y=0.1, w=0.2, h=0.2)
    base.update(kwargs)
    with pytest.raises(ValidationError):
        SerializedBbox(**base)
