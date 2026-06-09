# AWS Resume Analyzer

## Project Overview

This project automatically analyzes resumes uploaded to Amazon S3.

### Workflow

1. Upload PDF Resume to S3
2. S3 triggers AWS Lambda
3. Lambda uses Amazon Textract
4. Skills are extracted
5. Results are stored in DynamoDB

## AWS Services Used

- Amazon S3
- AWS Lambda
- Amazon Textract
- Amazon DynamoDB
- IAM

## Architecture

S3 → Lambda → Textract → DynamoDB

## Sample Output

{
  "ResumeID": "resume.pdf",
  "Skills": ["Python", "AWS", "SQL", "Java", "Tableau", "PowerBI"],
  "Score": 60
}


**ARCHITECHURE**
+------------+
| Resume PDF |
+------------+
       |
       v
+------------+
|    S3      |
|  Bucket    |
+------------+
       |
       v
+------------+
|   Lambda   |
| ResumeAnalyzer |
+------------+
       |
       v
+------------+
|  Textract  |
+------------+
       |
       v
+------------+
| DynamoDB   |
|  Resume    |
+------------+
