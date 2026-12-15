from django.shortcuts import render

from rest_framework.views import APIView

from rest_framework.response import Response

from .serializers import ProfileSerializer

# Create your views here.

class RegisterView(APIView):

    serializer_class = ProfileSerializer

    def post(self,request,*args,**kwargs):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():

            password = serializer.validated_data.get('password')

            profile = serializer.save()

            profile.set_password(password)

            profile.save()

            data = {'msg':'user created successfully'}

            return Response(data,status=201)

        return Response(serializer.errors,status=400)

    