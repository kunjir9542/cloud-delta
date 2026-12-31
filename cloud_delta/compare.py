from cloud_delta.models import Status
from cloud_delta.schemas import s3_schema


def check_compliance_recursion(actual, expected) -> Status:
    is_unknown = False

    """Base Case. Check for equality"""
    if not isinstance(expected, (dict, list)):
        return Status.COMPLIANCE if actual == expected else Status.OUT_OF_COMPLIANCE

    else:

        if type(expected) != type(actual):
            return Status.UNKNOWN

        if type(expected) is list:

            """More properties expected than what is actually given"""
            if len(expected) > len(actual):
                return Status.OUT_OF_COMPLIANCE
            """No properties expected and actual has no properties"""
            if len(expected) == 0 or (len(expected) == 0 and len(actual) == 0):
                return Status.COMPLIANCE

            """Assuming positional prefix matching from requests"""
            for i in range(len(expected)):
                property_status = check_compliance_recursion(actual[i], expected[i])          
                match property_status:
                    case Status.OUT_OF_COMPLIANCE:
                        return Status.OUT_OF_COMPLIANCE
                    case Status.UNKNOWN:
                        is_unknown = True
                        
        else:

            for prop in expected:
                    
                    if actual is None or prop not in actual:
                        is_unknown = True

                    else:
                    
                        property_status = check_compliance_recursion(actual[prop], expected[prop])
                
                        match property_status:
                            case Status.OUT_OF_COMPLIANCE:
                                return Status.OUT_OF_COMPLIANCE
                            case Status.UNKNOWN:
                                is_unknown = True
                
        
        return Status.UNKNOWN if is_unknown else Status.COMPLIANCE





def is_compliant(actual: s3_schema.S3BucketConfigs, expected: s3_schema.S3BucketConfigs) -> Status:
    return check_compliance_recursion(actual, expected)
        

  

    