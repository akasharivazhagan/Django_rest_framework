from rest_framework.views import APIView
from rest_framework.response import Response
from .models import *
from .serializers import *
from rest_framework.decorators import api_view


class studentApI(APIView):
    
    def get(self,request): #get is using for read data
        students = student.objects.all()  #non readable format for frontend
        data = []
        for i in students:
            student_dict = {
                'id':i.id,
                'name':i.name,
                'age':i.age,
                'date_of_birth':i.date_of_birth,
                'location':i.location
            }
            data.append(student_dict)
        return Response(data)
    
    def post(self,request): #post is using for create data
        print(request.data) #just reference
        new_student = student(name=request.data['name'],age=request.data['age'],date_of_birth=request.data['date_of_birth'],location=request.data['location'])
        new_student.save()
     
        return Response("data is created")
    
    def patch(self,request,student_id): #put or patch is using for update data
        student_data = student.objects.filter(id=student_id)
        student_data.update(name=request.data['name'],age=request.data['age'],date_of_birth=request.data['date_of_birth'],location=request.data['location'])
        
        return Response("data is updated")
    
    def delete(self,request,student_id): #delete is using for delete data
        student_data = student.objects.get(id=student_id)
        student_data.delete()
        
        return Response("data is deleted")
    
#serializer is used for converting non readable format to readable format and vice versa. It is used for validation and deserialization. It is used for converting complex data types, such as querysets and model instances, into native Python datatypes that can then be easily rendered into JSON, XML or other content types. It also provides deserialization, allowing parsed data to be converted back into complex types, after first validating the incoming data.

class teacherApI(APIView):
    
    def post(self,request):
        new_teacher = teacherSerializer(data = request.data)
        if new_teacher.is_valid():
            new_teacher.save()
            return Response("data is created")
        else:
            return Response(new_teacher.errors)   
    
    def get(self,request,teacher_id=None):
        if teacher_id == None:
            teachers = teacher.objects.all()
            all_teachers = teacherSerializer(teachers,many=True).data
            return Response(all_teachers)
        else:
            teacher_data = teacher.objects.get(id=teacher_id)
            teacher_data_by_id = teacherSerializer(teacher_data)
            return Response(teacher_data_by_id.data)
        
    
    def patch(self,request,teacher_id):
        teacher_data = teacher.objects.get(id=teacher_id)
        update_teacher = teacherSerializer(teacher_data,data=request.data, partial=True)
        if update_teacher.is_valid():
            update_teacher.save()
            return Response("data is updated")
        else:
            return Response(update_teacher.errors)
        
    def put(self,request,teacher_id):
        teacher_data = teacher.objects.get(id=teacher_id)
        update_teacher = teacherSerializer(teacher_data,data=request.data, partial=True)
        if update_teacher.is_valid():
            update_teacher.save()
            return Response("data is updated")
        else:
            return Response(update_teacher.errors)
        
    def delete(self,request,teacher_id):
        teacher_data = teacher.objects.get(id=teacher_id)
        teacher_data.delete()
        return Response("data is deleted")
    

class ranksheetApI(APIView):
    
    def post(self,request):
        
        total = request.data["tamil"] + request.data["english"] + request.data["maths"] + request.data["science"] + request.data["social"]
        
        avarage = total / 5
        
        if (request.data["tamil"] >= 35) and (request.data["english"] >= 35) and (request.data["maths"] >= 35) and (request.data["science"] >= 35) and (request.data["social"] >= 35):
            result = True
        else:
            result = False
        
        new_data = ranksheet(tamil=request.data["tamil"],english=request.data["english"],maths=request.data["maths"],science=request.data["science"],social=request.data["social"],total=total,avarage=avarage,result=result)
        new_data.save()
        
        return Response("data is created") 
    
    def get(self,request,id=None):
        if id == None:
            all_data = ranksheet.objects.all()
            all_data_by_serializer = ranksheetSerializer(all_data,many=True)
            return Response(all_data_by_serializer.data)
        else:
            data_by_id = ranksheet.objects.get(id=id)
            data_by_id_serializer = ranksheetSerializer(data_by_id)
            return Response(data_by_id_serializer.data)
        
    def patch(self,request,id):
        data_by_id = ranksheet.objects.get(id=id)
        total = request.data["tamil"] + request.data["english"] + request.data["maths"] + request.data["science"] + request.data["social"]
        avarage = total / 5
        
        if (request.data["tamil"] >= 35) and (request.data["english"] >= 35) and (request.data["maths"] >= 35) and (request.data["science"] >= 35) and (request.data["social"] >= 35):
            result = True
        else:
            result = False
        
        update_data = ranksheetSerializer(data_by_id,data=request.data, partial=True)
        if update_data.is_valid():
            update_data.save()
            return Response("data is updated")
        else:
            return Response(update_data.errors)
        
    def put(self,request,id):
        data_by_id = ranksheet.objects.get(id=id)
        total = request.data["tamil"] + request.data["english"] + request.data["maths"] + request.data["science"] + request.data["social"]
        avarage = total / 5
        
        if (request.data["tamil"] >= 35) and (request.data["english"] >= 35) and (request.data["maths"] >= 35) and (request.data["science"] >= 35) and (request.data["social"] >= 35):
            result = True
        else:
            result = False
        
        update_data = ranksheetSerializer(data_by_id,data=request.data, partial=True)
        if update_data.is_valid():
            update_data.save()
            return Response("data is updated")
        else:
            return Response(update_data.errors)
        
    def delete(self,request,id):
        data_by_id = ranksheet.objects.get(id=id)
        data_by_id.delete()
        return Response("data is deleted")
    

#function based api view
# from rest_framework.decorators import api_view

@api_view(['GET','POST'])
def teacher_api(request):
    if request.method == 'POST':
        new_teacher = teacherSerializer(data = request.data)
        if new_teacher.is_valid():
            new_teacher.save()
            return Response("data is created")
    elif request.method == 'GET':
        teachers = teacher.objects.all()
        all_teachers = teacherSerializer(teachers,many=True)
        return Response(all_teachers.data)
    
    
@api_view(['GET','PATCH','PUT','DELETE']) 
def teacher_api_by_id(request,teacher_id):
    if request.method == 'GET':
        teacher_data = teacher.objects.get(id=teacher_id)
        teacher_data_by_id = teacherSerializer(teacher_data)
        return Response(teacher_data_by_id.data)   
    elif request.method == 'PATCH':
        teacher_data = teacher.objects.get(id=teacher_id)
        update_teacher = teacherSerializer(teacher_data,data=request.data)
        if update_teacher.is_valid():
            update_teacher.save()
            return Response("data is updated")
        else:
            return Response(update_teacher.errors)
    elif request.method == 'PUT':
        teacher_data = teacher.objects.get(id=teacher_id)
        update_teacher = teacherSerializer(teacher_data,data=request.data)
        if update_teacher.is_valid():
            update_teacher.save()
            return Response("data is updated")
        else:
            return Response(update_teacher.errors)
    elif request.method == 'DELETE':
        teacher_data = teacher.objects.get(id=teacher_id)
        teacher_data.delete()
        return Response("data is deleted")