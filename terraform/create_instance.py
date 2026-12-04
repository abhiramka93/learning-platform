import boto3

ec2 = boto3.resource('ec2',region_name='ap-south-2')

instances = ec2.create_instances(
    ImageId='ami-0c24c764e44ed98f2',
    MinCount=1,
    MaxCount=1,
    InstanceType='t3.micro',
    TagSpecifications=[{
        'ResourceType': 'instance',
        'Tags': [{'Key': 'Name', 'Value': 'Web-Server'}]
    }]
)

print(f"Created instance: {instances[0].id}")