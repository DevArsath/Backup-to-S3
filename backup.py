# Simple Backup/Restore utility using boto3
import argparse, os, sys
import boto3
from botocore.exceptions import ClientError

s3 = boto3.client('s3')

def upload_folder(bucket, source, prefix=''):
    for root, dirs, files in os.walk(source):
        for fname in files:
            path = os.path.join(root, fname)
            key = os.path.join(prefix, os.path.relpath(path, source)).replace('\\','/')
            print('Uploading', path, '->', key)
            s3.upload_file(path, bucket, key)
    print('Upload complete.')

def list_objects(bucket, prefix=''):
    resp = s3.list_objects_v2(Bucket=bucket, Prefix=prefix)
    for obj in resp.get('Contents', []):
        print(obj['Key'], obj['LastModified'], obj['Size'])

def download_object(bucket, key, dest):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    s3.download_file(bucket, key, dest)
    print('Downloaded', key, 'to', dest)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source')
    parser.add_argument('--bucket', required=True)
    parser.add_argument('--prefix', default='')
    parser.add_argument('--list', action='store_true')
    parser.add_argument('--restore')
    parser.add_argument('--dest')
    args = parser.parse_args()
    if args.list:
        list_objects(args.bucket, args.prefix)
        return
    if args.restore:
        if not args.dest:
            print('Provide --dest for restore')
            sys.exit(1)
        download_object(args.bucket, args.restore, args.dest)
        return
    if not args.source:
        print('Provide --source to backup')
        sys.exit(1)
    upload_folder(args.bucket, args.source, args.prefix)

if __name__ == '__main__':
    main()
