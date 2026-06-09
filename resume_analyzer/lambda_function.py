import json
import boto3

textract = boto3.client('textract')
dynamodb = boto3.resource('dynamodb')

table = dynamodb.Table('Resume')

def lambda_handler(event, context):

    print("Lambda Started")
    print(event)

    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    response = textract.detect_document_text(
        Document={
            'S3Object': {
                'Bucket': bucket,
                'Name': key
            }
        }
    )

    text = ""

    for item in response["Blocks"]:
        if item["BlockType"] == "LINE":
            text += item["Text"] + " "

    skills = [
        "Python",
        "AWS",
        "SQL",
        "Docker",
        "Linux",
        "Java",
        "PowerBI",
        "Tableau",
        "MySQL",
        "Numpy"
    ]

    found_skills = []

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    score = len(found_skills) * 10

    table.put_item(
        Item={
            "ResumeID": key,
            "Skills": found_skills,
            "Score": score
        }
    )

    return {
        "statusCode": 200,
        "body": "Processed Successfully"
    }