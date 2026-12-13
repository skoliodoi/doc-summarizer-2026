import os

import boto3
from dotenv import load_dotenv

load_dotenv()

PROFILE_NAME = os.environ["AWS_PROFILE_NAME"]

session = boto3.Session(profile_name=PROFILE_NAME)
