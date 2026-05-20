from rest_framework import serializers


def validate_not_blank(value: str, field_name: str) -> str:
    normalized_value = value.strip()
    if not normalized_value:
        raise serializers.ValidationError(f"{field_name} cannot be empty.")
    return normalized_value
