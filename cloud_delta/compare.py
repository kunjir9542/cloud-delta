from models import Status
from schemas import s3_schema


def is_compliant(actual: s3_schema.S3BucketConfigs, expected: s3_schema.S3BucketConfigs) -> Status:

    is_unknown = False
    for field in fields(actual):

        act_val = getattr(actual, field.name)
        exp_val = getattr(expected, field.name)

        

        if act_val == exp_val or exp_val is None:
            continue
        
        if act_val is None:
            is_unknown = True
            continue


        return Status.OUT_OF_COMPLIANCE

    return Status.UNKNOWN if is_unknown else Status.COMPLIANCE