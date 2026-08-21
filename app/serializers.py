from rest_framework import serializers
from .models import Applicant

class ApplicantSerializers(serializers.ModelSerializer):
    class Meta:
        model = Applicant
        fields = ['id', 'full_name', 'email', 'age', 'phone', 'experience_years', 'expected_salary', 'github', 'portfolio', 'usmon', 'CV']
    
    def validate_full_name(self, value):
        if any(char.isdigit() for char in value):
            raise serializers.ValidationError("Ismda hech qanday raqam ishtirok etmaydi! ")
        
        return value
    
    def validate_email(self, value):
        if Applicant.objects.filter(email=value).exists():
            raise serializers.ValidationError("Bu email allaqachon ruyhatdan utgan! ")
        return value
    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError("Siz apply qilishingiz uchun 18 yoshdan katta bulishingiz kerak! ")
        return value
    
    def validate_phone(self, value):
        if not value.startswith("+998"):
            raise serializers.ValidationError("Telefon raqam uzbek nomer bulishi kerak! ")
        
        return value
    
    def validate_github(self, value):
        if not value.startswith("github.com"):
            serializers.ValidationError("Github linkini tug'ri kiriting: ")
        return value
            
