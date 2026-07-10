from rest_framework import serializers
from course.models import Course,Lesson,SupportingDoc,Quiz


class SupportingDocSerializer(serializers.ModelSerializer):
    file = serializers.FileField(required=False)
    class Meta:
        model = SupportingDoc
        fields = ('lesson','title','file')


class QuizSerializer(serializers.ModelSerializer):
     class Meta:
        model = Quiz
        fields = ('id','lesson','question','answer_choices','correct_choice')


class LessonSerializer(serializers.ModelSerializer):
    video = serializers.FileField(required=False)
    supporting_docs = SupportingDocSerializer(many=True,read_only=True)
    quizzes = QuizSerializer(many=True,read_only=True)
    class Meta:
        model = Lesson
        fields = ('id','course','title','content','video','order','supporting_docs',"quizzes")


class CourseSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True,read_only=True)
    class Meta:
        model = Course
        fields = ('id','title','description','lessons')

    


"""
Lesson Table:
id  course  title       content       order
1   1       lesson1     asdasdf       1
2   1       lesson2     asdfasdf      2


lesson = Lesson.objects.get(id=1)
course = lesson.course

course = Course.objects.get(id=1)
lessons = course.lessons

lesson_api_response = 
[
    {
        "id":1,
        "title":"lesson1",
        "content":"assdas",
        "course":1
        "quiz":[
        
        ],
        "supporting_docs":[
        
        ]

    },
    {
        "id":2,
        "title":"lesson1",
        "content":"assdas",
        "course"1

    }
]

course_api_response = [
    {
        "id":1,
        "title":"course 1",
        "description":"asdfadsfas",
        "instructor":"John",
        "lesson":[
                {
                    "id":1,
                    "title":"lesson1",
                    "content":"assdas",
                    "course":1

                },
                {
                    "id":2,
                    "title":"lesson1",
                    "content":"assdas",
                    "course"1

                }
            ]
    }
]

quiz_api_response = 
[
    {
        "id":1,
        "question":"quiz1",
        "answer_choices":('a','b','c','d'),
        "correct_answer":'a',
        "lesson":1

    },
     {
        "id":2,
        "question":"quiz2",
        "answer_choices":('a','b','c','d'),
        "correct_answer":'b',
        "lesson":1

    },
]
"""
