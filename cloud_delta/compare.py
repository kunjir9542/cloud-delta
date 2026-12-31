from cloud_delta.models import Status
from cloud_delta.schemas import s3_schema




def check_compliance_recursion(actual, expected) -> Status:
    """Recursively compare configuration values using depth-first traversal.

    Propagate unknown results while continuing to evaluate remaining
    properties. Return immediately upon detecting a confirmed discrepancy.
    """
    is_unknown = False

    # Base Case. Check for equality
    if not isinstance(expected, (dict, list)):
        return Status.COMPLIANCE if actual == expected else Status.OUT_OF_COMPLIANCE

    else:
        if type(expected) != type(actual):
            return Status.UNKNOWN

        if type(expected) is list:
            # More properties expected than what is actually given
            if len(expected) > len(actual):
                return Status.OUT_OF_COMPLIANCE

            # Assuming positional prefix matching from requests
            for i in range(len(expected)):
                property_status = check_compliance_recursion(actual[i], expected[i])
                match property_status:
                    case Status.OUT_OF_COMPLIANCE:
                        return Status.OUT_OF_COMPLIANCE
                    case Status.UNKNOWN:
                        is_unknown = True

        else:
            for prop in expected:
                if prop not in actual:
                    is_unknown = True

                else:
                    property_status = check_compliance_recursion(
                        actual[prop], expected[prop]
                    )

                    match property_status:
                        case Status.OUT_OF_COMPLIANCE:
                            return Status.OUT_OF_COMPLIANCE
                        case Status.UNKNOWN:
                            is_unknown = True

        return Status.UNKNOWN if is_unknown else Status.COMPLIANCE


def is_compliant(
    actual: s3_schema.S3BucketConfigs, expected: s3_schema.S3BucketConfigs
) -> Status:
    """Evaluates an S3 bucket configuration against an expected baseline.

    Recursively compares nested dictionaries and lists, evaluating only
    properties specified in the expected configuration. Additional properties
    in the actual configuration are ignored. Lists are compared positionally,
    with additional trailing elements in the actual list permitted.

    Assumes both configurations have been validated before comparison.
    An empty baseline is considered compliant.

    Args:
        actual: The observed S3 bucket configuration.
        expected: The user-defined configuration baseline.

    Returns:
        Status.COMPLIANCE if all expected properties match.
        Status.OUT_OF_COMPLIANCE if any confirmed discrepancy exists.
        Status.UNKNOWN if required properties are unavailable and no
        confirmed discrepancies exist.

        Confirmed discrepancies take precedence over unknown results.
    """
    return check_compliance_recursion(actual, expected)
