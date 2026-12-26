from cloud_delta import models
import pytest



@pytest.mark.parametrize(
    "actual, expected, expected_status",
    [
        (models.BucketConfigs(1, 2), models.BucketConfigs(1, 2), models.Status.COMPLIANCE),
        (models.BucketConfigs(2, 1), models.BucketConfigs(1, 2), models.Status.OUT_OF_COMPLIANCE),
        (models.BucketConfigs(2, 1), models.BucketConfigs(None, 1), models.Status.COMPLIANCE),
        (models.BucketConfigs(None, 1), models.BucketConfigs(None, 1), models.Status.COMPLIANCE),
        (models.BucketConfigs(1, None), models.BucketConfigs(1, None), models.Status.COMPLIANCE),
        (models.BucketConfigs(None, 2), models.BucketConfigs(2, 2), models.Status.UNKNOWN),
        (models.BucketConfigs(None, 2), models.BucketConfigs(2, 1), models.Status.OUT_OF_COMPLIANCE)
    ],
)
def test_comparison(actual, expected, expected_status):
    assert models.is_compliant(actual, expected) == expected_status
