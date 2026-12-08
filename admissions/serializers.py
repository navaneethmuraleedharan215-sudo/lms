from rest_framework import serializers
from datetime import datetime
from admissions.models import Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):

    student = serializers.StringRelatedField(read_only=True)
    course = serializers.StringRelatedField(read_only=True)

    class Meta:

        model = Enrollment

        fields = "__all__"

        read_only_fields = ["id","student","course","created_at","updated_at"]