# Creating a bucket and migrating a file to GCP #

from google.cloud import storage
import os

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "key.json"

project_id = 'durable-footing-471609-v7'
bucket_name = 'first_cloud_bucket'

storage_client = storage.Client()
bucket = storage_client.create_bucket(bucket_name, location='us', project=project_id)
print(f'Bucket {bucket_name} created.')

new_file = 'hello.txt'
with open(new_file, 'w') as file:
    file.write("Hello cloud!")
print(f'File {new_file} created.')

blob = bucket.blob(new_file)
blob.upload_from_filename(new_file)
print(f'File {new_file} was migrated successfully to GCP.')



