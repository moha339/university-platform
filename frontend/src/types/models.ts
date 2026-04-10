/**
 * Type definitions for API models
 */

export interface User {
  id: number;
  email: string;
  first_name: string;
  last_name: string;
  phone_number: string;
  is_verified: boolean;
  preferred_language: 'en' | 'ar';
  created_at: string;
}

export interface University {
  id: number;
  name_en: string;
  name_ar: string;
  slug: string;
  logo: string;
  cover_image: string;
  description_short_en: string;
  description_short_ar: string;
  description_full_en: string;
  description_full_ar: string;
  country: string;
  city: string;
  status: 'active' | 'inactive' | 'featured';
  created_at: string;
}

export interface Program {
  id: number;
  university: number;
  name_en: string;
  name_ar: string;
  degree_level: 'bachelor' | 'master' | 'phd' | 'diploma';
  specialization_category: string;
  tuition_fees: number;
  study_language: 'en' | 'ar' | 'both';
  status: 'active' | 'inactive' | 'featured';
  created_at: string;
}

export interface Application {
  id: number;
  applicant: number;
  university: number;
  program: number;
  status: 'draft' | 'submitted' | 'under_review' | 'accepted' | 'rejected' | 'withdrawn';
  created_at: string;
  submitted_at: string | null;
  updated_at: string;
}

export interface Document {
  id: number;
  application: number;
  document_type: string;
  original_filename: string;
  status: 'pending_review' | 'approved' | 'rejected' | 'requested_reupload';
  upload_date: string;
}

export interface SiteSettings {
  site_name_en: string;
  site_name_ar: string;
  logo: string;
  primary_color: string;
  secondary_color: string;
  accent_color: string;
  facebook_url: string;
  twitter_url: string;
  email: string;
  phone: string;
}
