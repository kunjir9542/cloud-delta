import pytest

from cloud_delta.models import Status
from cloud_delta.compare import is_compliant


@pytest.mark.parametrize(
    "actual, expected, expected_status",
    [
        # Exact match
        (
            {"versioning": {"Status": "Enabled"}},
            {"versioning": {"Status": "Enabled"}},
            Status.COMPLIANCE
        ),

        # Different values
        (
            {"versioning": {"Status": "Suspended"}},
            {"versioning": {"Status": "Enabled"}},
            Status.OUT_OF_COMPLIANCE
        ),

        # Extra actual properties
        (
            {"versioning": {"Status": "Enabled", "MFADelete": "Disabled"}},
            {"versioning": {"Status": "Enabled"}},
            Status.COMPLIANCE
        ),

        # Extra actual configuration
        (
            {
                "versioning": {"Status": "Enabled"},
                "public_access": {"BlockPublicAcls": False}
            },
            {"versioning": {"Status": "Enabled"}},
            Status.COMPLIANCE
        ),

        # Matching False values
        (
            {"public_access": {"BlockPublicAcls": False}},
            {"public_access": {"BlockPublicAcls": False}},
            Status.COMPLIANCE
        ),

        # Boolean mismatch
        (
            {"public_access": {"BlockPublicPolicy": False}},
            {"public_access": {"BlockPublicPolicy": True}},
            Status.OUT_OF_COMPLIANCE
        ),
    ]
)
def test_basic_comparison(actual, expected, expected_status):
    assert is_compliant(actual, expected) == expected_status

@pytest.mark.parametrize(
    "actual, expected, expected_status",
    [
        # Missing entire configuration
        (
            {},
            {"versioning": {"Status": "Enabled"}},
            Status.UNKNOWN
        ),
        #Missing everything
        (
                    {},
                    {},
                    Status.COMPLIANCE
                ),

        #Nothing is expected
        (
                    {"public_access": {"BlockPublicAcls": True}},
                    {},
                    Status.COMPLIANCE
                ),



        # Missing nested property
        (
            {"public_access": {"BlockPublicAcls": True}},
            {"public_access": {"BlockPublicPolicy": True}},
            Status.UNKNOWN
        ),

        # Unavailable actual configuration
        (
            {"versioning": None},
            {"versioning": {"Status": "Enabled"}},
            Status.UNKNOWN
        ),

        # Unknown followed by confirmed mismatch
        (
            {
                "versioning": None,
                "public_access": {"BlockPublicAcls": False}
            },
            {
                "versioning": {"Status": "Enabled"},
                "public_access": {"BlockPublicAcls": True}
            },
            Status.OUT_OF_COMPLIANCE
        ),

        # Confirmed mismatch followed by unknown
        (
            {
                "public_access": {"BlockPublicAcls": False},
                "versioning": None
            },
            {
                "public_access": {"BlockPublicAcls": True},
                "versioning": {"Status": "Enabled"}
            },
            Status.OUT_OF_COMPLIANCE
        ),

        # Compliant configuration alongside unknown
        (
            {
                "versioning": {"Status": "Enabled"},
                "public_access": None
            },
            {
                "versioning": {"Status": "Enabled"},
                "public_access": {"BlockPublicAcls": True}
            },
            Status.UNKNOWN
        ),
    ]
)
def test_missing_values(actual, expected, expected_status):
    assert is_compliant(actual, expected) == expected_status

@pytest.mark.parametrize(
    "actual, expected, expected_status",
    [
        # Matching encryption rules
        (
            {"encryption": {"Rules": [{"BucketKeyEnabled": True}]}},
            {"encryption": {"Rules": [{"BucketKeyEnabled": True}]}},
            Status.COMPLIANCE
        ),

        # Different encryption rules
        (
            {"encryption": {"Rules": [{"BucketKeyEnabled": False}]}},
            {"encryption": {"Rules": [{"BucketKeyEnabled": True}]}},
            Status.OUT_OF_COMPLIANCE
        ),

        # Partial nested rule match
        (
            {
                "encryption": {
                    "Rules": [
                        {
                            "ApplyServerSideEncryptionByDefault": {
                                "SSEAlgorithm": "aws:kms",
                                "KMSMasterKeyID": "example-key"
                            },
                            "BucketKeyEnabled": True
                        }
                    ]
                }
            },
            {
                "encryption": {
                    "Rules": [
                        {
                            "ApplyServerSideEncryptionByDefault": {
                                "SSEAlgorithm": "aws:kms"
                            }
                        }
                    ]
                }
            },
            Status.COMPLIANCE
        ),

        # Deeply nested mismatch
        (
            {
                "encryption": {
                    "Rules": [
                        {
                            "ApplyServerSideEncryptionByDefault": {
                                "SSEAlgorithm": "AES256"
                            }
                        }
                    ]
                }
            },
            {
                "encryption": {
                    "Rules": [
                        {
                            "ApplyServerSideEncryptionByDefault": {
                                "SSEAlgorithm": "aws:kms"
                            }
                        }
                    ]
                }
            },
            Status.OUT_OF_COMPLIANCE
        ),

        # List of primitive values
        (
            {
                "encryption": {
                    "Rules": [
                        {"BlockedEncryptionTypes": {
                            "EncryptionType": ["SSE-C"]
                        }}
                    ]
                }
            },
            {
                "encryption": {
                    "Rules": [
                        {"BlockedEncryptionTypes": {
                            "EncryptionType": ["NONE"]
                        }}
                    ]
                }
            },
            Status.OUT_OF_COMPLIANCE
        ),
    ]
)

def test_encryption(actual, expected, expected_status):
    assert is_compliant(actual, expected) == expected_status

@pytest.mark.parametrize(
    "actual, expected, expected_status",
    [
        pytest.param(
            {"encryption": {"Rules": []}},
            {"encryption": {"Rules": [{"BucketKeyEnabled": True}]}},
            Status.OUT_OF_COMPLIANCE,
            id="empty-actual-list"
        ),

        pytest.param(
            {"encryption": {"Rules": [{"BucketKeyEnabled": True}]}},
            {"encryption": {"Rules": []}},
            Status.COMPLIANCE,
            id="empty-expected-list"
        ),

        pytest.param(
            {"encryption": {"Rules": []}},
            {"encryption": {"Rules": []}},
            Status.COMPLIANCE,
            id="both-lists-empty"
        ),

        pytest.param(
            {
                "encryption": {
                    "Rules": [{"BucketKeyEnabled": True}]
                }
            },
            {
                "encryption": {
                    "Rules": [
                        {"BucketKeyEnabled": True},
                        {"BucketKeyEnabled": False}
                    ]
                }
            },
            Status.OUT_OF_COMPLIANCE,
            id="actual-list-shorter"
        ),

        pytest.param(
            {
                "encryption": {
                    "Rules": [
                        {"BucketKeyEnabled": True},
                        {"BucketKeyEnabled": False}
                    ]
                }
            },
            {
                "encryption": {
                    "Rules": [{"BucketKeyEnabled": True}]
                }
            },
            Status.COMPLIANCE,
            id="actual-list-longer"
        ),

        pytest.param(
            {
                "encryption": {
                    "Rules": [
                        {"BlockedEncryptionTypes": {
                            "EncryptionType": []
                        }}
                    ]
                }
            },
            {
                "encryption": {
                    "Rules": [
                        {"BlockedEncryptionTypes": {
                            "EncryptionType": ["SSE-C"]
                        }}
                    ]
                }
            },
            Status.OUT_OF_COMPLIANCE,
            id="nested-primitive-list-shorter"
        ),
    ]
)
def test_list_lengths(actual, expected, expected_status):
    assert is_compliant(actual, expected) == expected_status




