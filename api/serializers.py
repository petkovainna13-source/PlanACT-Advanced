from rest_framework import serializers

from discussions.models import Message


class MessageSerializer(serializers.ModelSerializer):
    author=serializers.CharField(source='author.username',read_only=True,default="Deleted User")
    class Meta:
        model = Message
        fields = ('id','author','text','created_at')
