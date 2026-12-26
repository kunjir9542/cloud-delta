from typing import Literal, TypedDict


class ApplyServerSideEncryptionByDefaultDict(TypedDict, total = False):
        SSEAlgorithm: Literal["AES256", "aws:fsx", "aws:backup", "aws:kms", "aws:kms:dsse"]
        KMSMasterKeyID: str

class BlockedEncryptionTypesDict(TypedDict, total = False):
    EncryptionType: list[Literal["NONE", "SSE-C"]]

class RuleDict(TypedDict, total = False):
    ApplyServerSideEncryptionByDefault: ApplyServerSideEncryptionByDefaultDict
    BucketKeyEnabled: bool
    BlockedEncryptionTypes: BlockedEncryptionTypesDict




class Encryption(TypedDict, total = False):
     Rules: list[RuleDict]
    
class Version(TypedDict, total = False):
    Status: Literal["Enabled", "Suspended"]
    MFADelete: Literal["Enabled", "Disabled"]     

class PublicAccess(TypedDict, total = False):
    BlockPublicAcls: bool
    IgnorePublicAcls: bool
    BlockPublicPolicy: bool
    RestrictPublicBuckets: bool


class S3BucketConfigs(TypedDict, total = False):
    versioning: Version | None
    encryption: Encryption | None
    public_access: PublicAccess | None