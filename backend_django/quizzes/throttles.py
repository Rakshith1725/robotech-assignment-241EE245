"""
Custom throttle classes for rate limiting submission APIs.
"""

from rest_framework.throttling import SimpleRateThrottle
from rest_framework.throttling import AnonRateThrottle, UserRateThrottle


class QuizSubmissionThrottle(UserRateThrottle):
    """
    Rate limiting for quiz submission endpoints.
    - Authenticated users: 10 submissions per hour
    - Anonymous users: 5 submissions per hour per IP
    """
    scope = 'quiz_submission'
    
    def get_cache_key(self):
        if self.request.user and self.request.user.is_authenticated:
            return f'quiz_submission_{self.request.user.id}'
        return f'quiz_submission_anon_{self.get_ident()}'


class AnonQuizSubmissionThrottle(AnonRateThrottle):
    """Rate limiting for anonymous quiz submissions."""
    scope = 'anon_quiz_submission'


class QuizJoinThrottle(SimpleRateThrottle):
    """
    Rate limiting for quiz join attempts.
    - Prevents brute force code attacks
    """
    scope = 'quiz_join'
    
    def get_cache_key(self):
        # Rate limit per IP address
        return f'quiz_join_{self.get_ident()}'


class QuizStartThrottle(UserRateThrottle):
    """
    Rate limiting for quiz start attempts.
    - Prevents repeated quiz starts
    """
    scope = 'quiz_start'
    
    def get_cache_key(self):
        if self.request.user and self.request.user.is_authenticated:
            return f'quiz_start_{self.request.user.id}'
        return f'quiz_start_anon_{self.get_ident()}'


class QuizUpdateResponsesThrottle(SimpleRateThrottle):
    """
    Rate limiting for quiz response updates (Auto-save).
    - More lenient to allow frequent auto-saving
    """
    scope = 'quiz_update_responses'
    
    def get_cache_key(self):
        if self.request.user and self.request.user.is_authenticated:
            return f'quiz_responses_{self.request.user.id}'
        return f'quiz_responses_anon_{self.get_ident()}'


class FormSubmissionThrottle(SimpleRateThrottle):
    """
    Rate limiting for form submission endpoints.
    """
    scope = 'form_submission'
    
    def get_cache_key(self):
        if self.request.user and self.request.user.is_authenticated:
            return f'form_submission_{self.request.user.id}'
        return f'form_submission_anon_{self.get_ident()}'
