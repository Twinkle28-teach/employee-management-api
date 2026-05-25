from rest_framework import serializers
from .models import Employee
import re

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'

    #Email validation
    def validate_email(self,value):
        if not value.endswith('@company.com'):
            raise serializers.ValidationError("Email must be from company domain")
        return value
    
    #Salary validation 
    def validate_salary(self,value):
        if value <=0:
            raise serializers.ValidationError("salary must be positive")
        return value
    
    #emp_id validation
    def validate_emp_id(self,value):
        pattern = r'^EMP\d+$'

        if not re.match(pattern,value):
            raise serializers.ValidationError("emp_id must be like EMP123")
        return value
        