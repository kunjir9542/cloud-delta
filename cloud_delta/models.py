from enum import Enum
from dataclasses import dataclass, fields

class Status(Enum):
    COMPLIANCE = 0
    OUT_OF_COMPLIANCE = 1
    UNKNOWN = -1

@dataclass
class Json_Outputs:
    resource: int | None
    resource2: int | None


def is_compliant(actual: Json_Outputs, expected: Json_Outputs) -> Status:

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

    
        


    



