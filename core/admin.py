from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Question, Answer, Result, Career, University, MentorQuestion

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        (None, {'fields': ('yosh', 'jins')}),
    )
    list_display = ('username', 'email', 'yosh', 'jins', 'is_staff', 'is_active')
    search_fields = ('username', 'email')

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'direction')
    list_filter = ('direction',)

@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ('text', 'question')
    search_fields = ('text',)

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'math_score', 'logic_score', 'creative_score', 'communication_score', 'leadership_score', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username',)

@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):
    list_display = ('name', 'average_salary', 'study_duration', 'market_demand')
    search_fields = ('name',)

@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'website')
    search_fields = ('name', 'location')
    filter_horizontal = ('careers',)

@admin.register(MentorQuestion)
class MentorQuestionAdmin(admin.ModelAdmin):
    list_display = ('user', 'question_text', 'created_at', 'answered')
    list_filter = ('answered', 'created_at')
    search_fields = ('user__username', 'question_text')
