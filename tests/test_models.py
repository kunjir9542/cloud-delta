from cloud_delta import models
import pytest



@pytest.mark.parametrize(
    "actual, expected, expected_status",
    [
        (models.Json_Outputs(1, 2), models.Json_Outputs(1, 2), models.Status.COMPLIANCE),
        (models.Json_Outputs(2, 1), models.Json_Outputs(1, 2), models.Status.OUT_OF_COMPLIANCE),
        (models.Json_Outputs(2, 1), models.Json_Outputs(None, 1), models.Status.COMPLIANCE),
        (models.Json_Outputs(None, 1), models.Json_Outputs(None, 1), models.Status.COMPLIANCE),
        (models.Json_Outputs(1, None), models.Json_Outputs(1, None), models.Status.COMPLIANCE),
        (models.Json_Outputs(None, 2), models.Json_Outputs(2, 2), models.Status.UNKNOWN),
        (models.Json_Outputs(None, 2), models.Json_Outputs(2, 1), models.Status.OUT_OF_COMPLIANCE)
    ],
)
def test_comparison(actual, expected, expected_status):
    assert models.is_compliant(actual, expected) == expected_status
