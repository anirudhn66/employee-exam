from django.shortcuts import render

from rest_framework .views import APIView

from rest_framework .response import Response

from rest_framework.authentication import TokenAuthentication

from rest_framework.permissions import IsAuthenticated

from .models import Employee

from .serializers import EmployeeSerializer

# Create your views here.

class EmployeeCreateListCreateView(APIView):

    serializer_class = EmployeeSerializer

    authentication_classes = [TokenAuthentication]

    def get_permissions(self):

        permissions = [IsAuthenticated]

        return [permission() for permission in permissions]

    def get(self, request, *args, **kwargs):

        employee = Employee.objects.all()

        serializer = self.serializer_class(employee, many=True)

        return Response(serializer.data, status=200)

    def post(self,request,*args,**kwargs):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():

            serializer.save()

            data = {'msg':'employee created successfully'}

            return Response(data,status=201)

        return Response(serializer.errors,status = 400)


class EmployeeRetrieveUpdateDestroyView(APIView):

    serializer_class = EmployeeSerializer

    authentication_classes = [TokenAuthentication]

    def get_permissions(self):

        permissions = [IsAuthenticated]

        return [permission() for permission in permissions]

    def get(self,request,*args,**kwargs):

        id = kwargs.get('id')

        employee = Employee.objects.get(id=id)

        serializer = self.serializer_class(employee)

        return Response(serializer.data,status=200)

    def patch(self,request,*args,**kwargs):

        id = kwargs.get('id')

        employee = Employee.objects.get(id=id)

        serializer = self.serializer_class(data=request.data,instance=employee,partial=True)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data,status=200)

        return Response(serializer.errors,status=400)

    def delete(self,request,*args,**kwargs):

        id = kwargs.get('id')

        employee = Employee.objects.get(id=id)

        employee.delete()

        return Response({'msg':'employee deleted successfully'},status=200)

