import boto3

session = boto3.Session(profile_name="doc-summarizer")
sts = session.client("sts")

identity = sts.get_caller_identity()
print(identity["Arn"])
