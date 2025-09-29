from django.contrib import admin
from .models import Question, Choice

# Register your models here.

class choiceInline(admin.TabularInline):
    model = Choice
    extra =3

class QuestionAdmin(admin.ModelAdmin):
    fieldset = [(None, {"fields":["question_text"]}),
                ("Date Information", {"fields": ["pub_date"], "classes": ["collapse"]}),
                ]
    list_display = ["question_text", "pub_date", "was_published_recently"]
    list_filter = ["pub_date"]
    search_fields = ["uestion_text"]
    
    inlines = [choiceInline]
admin.site.register(Question, QuestionAdmin)