from rest_framework import serializers

from django.contrib.auth.models import User

class ProfileSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ['username','first_name','email','password']

        extra_kwargs = {'password':{'write_only':True}}