import json
import boto3

rekognition = boto3.client('rekognition')
sns = boto3.client('sns')

def lambda_handler(event, context):
    
    # Get bucket name and image name
    bucket = event['Records'][0]['s3']['bucket']['name']
    image = event['Records'][0]['s3']['object']['key']
    
    # Detect labels using Rekognition
    response = rekognition.detect_labels(
        Image={
            'S3Object': {
                'Bucket': bucket,
                'Name': image
            }
        },
        MaxLabels=5
    )
    
    # Extract labels
    labels = []
    for label in response['Labels']:
        labels.append(label['Name'])
    
    # Create message
    message = "Image " + image + " contains: " + ", ".join(labels)
    
    # Send email via SNS
    sns.publish(
        TopicArn='arn:aws:sns:us-east-1:951372800464:image-label-notification',
        Message=message,
        Subject='Image Analysis Result'
    )
    
    return {
        'statusCode': 200,
        'body': json.dumps('Success')
    }
