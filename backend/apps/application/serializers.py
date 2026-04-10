"""
Application serializers
"""
from rest_framework import serializers
from .models import Application, Document, DocumentReview


class DocumentReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentReview
        fields = ['id', 'reviewed_by', 'action', 'comment_en', 'comment_ar', 'reviewed_at']


class DocumentSerializer(serializers.ModelSerializer):
    reviews = DocumentReviewSerializer(many=True, read_only=True)
    
    class Meta:
        model = Document
        fields = [
            'id', 'application', 'document_type', 'original_filename', 'file',
            'file_size', 'mime_type', 'status', 'admin_comment_en', 'admin_comment_ar',
            'upload_date', 'reviewed_at', 'updated_at', 'reviews'
        ]
        read_only_fields = ['id', 'upload_date', 'file_size', 'mime_type', 'stored_filename', 'reviewed_at']


class ApplicationSerializer(serializers.ModelSerializer):
    documents = DocumentSerializer(many=True, read_only=True)
    
    class Meta:
        model = Application
        fields = [
            'id', 'applicant', 'university', 'program', 'status',
            'personal_info', 'contact_info', 'nationality', 'education_background',
            'notes_en', 'notes_ar', 'admin_notes', 'reviewed_by',
            'created_at', 'submitted_at', 'updated_at', 'documents'
        ]
        read_only_fields = ['id', 'applicant', 'created_at', 'submitted_at', 'updated_at', 'documents']
