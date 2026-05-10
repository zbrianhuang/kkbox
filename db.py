import boto3
from botocore.exceptions import ClientError

class DynamoDBHandler:
    def __init__(self, table_name='KKBox'):
        self.dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
        self.table = self.dynamodb.Table(table_name)

    def save_artist_top_songs(self, artist_id, artist_name, top_songs):
        try:
            formatted_songs = [
                {'song_id': s[0], 'song_name': s[1]} for s in top_songs
            ]

            item = {
                'PK': f'ARTIST#{artist_id}',
                'SK': 'METADATA',
                'artist_name': artist_name,
                'top_songs': formatted_songs
            }

            self.table.put_item(Item=item)
            print(f"Successfully saved data for artist: {artist_name}")

        except ClientError as e:
            print(f"Error saving to DynamoDB: {e.response['Error']['Message']}")
