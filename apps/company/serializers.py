from rest_framework import serializers

from .models import Company


class CompanyCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Company

        exclude = (
            "id",
            "company_code",
            "created_at",
            "updated_at",
        )

    def validate_phone(self, value):
        """
        Validate company phone number.
        """

        if len(value) < 10:
            raise serializers.ValidationError(
                "Phone number must contain at least 10 digits."
            )

        return value