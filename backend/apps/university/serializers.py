"""
University serializers
"""
from rest_framework import serializers
from .models import University, Program, ProgramRequiredDocument, UniversityGallery


class UniversityGallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = UniversityGallery
        fields = ['id', 'image', 'caption_en', 'caption_ar']


class UniversitySerializer(serializers.ModelSerializer):
    gallery = UniversityGallerySerializer(many=True, read_only=True)
    
    class Meta:
        model = University
        fields = [
            'id', 'name_en', 'name_ar', 'slug', 'logo', 'cover_image',
            'description_short_en', 'description_short_ar', 'description_full_en', 'description_full_ar',
            'country', 'city', 'address', 'map_latitude', 'map_longitude',
            'website_url', 'tuition_details_en', 'tuition_details_ar', 'study_language',
            'available_degree_levels', 'application_deadline', 'admission_requirements_en',
            'admission_requirements_ar', 'scholarship_info_en', 'scholarship_info_ar',
            'meta_description_en', 'meta_description_ar', 'status', 'created_at', 'gallery'
        ]
        read_only_fields = ['id', 'created_at', 'gallery']


class ProgramRequiredDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgramRequiredDocument
        fields = ['id', 'document_type', 'document_type_en', 'document_type_ar', 'is_optional', 'description_en', 'description_ar']


class ProgramSerializer(serializers.ModelSerializer):
    required_documents = ProgramRequiredDocumentSerializer(many=True, read_only=True)
    
    class Meta:
        model = Program
        fields = [
            'id', 'university', 'name_en', 'name_ar', 'slug', 'degree_level',
            'specialization_category', 'duration_months', 'tuition_fees', 'tuition_currency',
            'study_language', 'intake_periods', 'application_deadline', 'overview_en', 'overview_ar',
            'career_opportunities_en', 'career_opportunities_ar', 'requirements_en', 'requirements_ar',
            'meta_description_en', 'meta_description_ar', 'status', 'created_at', 'required_documents'
        ]
        read_only_fields = ['id', 'created_at', 'required_documents']
