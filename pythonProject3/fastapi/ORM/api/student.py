from fastapi import APIRouter,Request
from models import *
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel,field_validator,Field
from typing import List
#from ORM import models
import os
api_student = APIRouter()

@api_student.get("/index")
async def get_html(request:Request):
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    print("1")
    templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))
    stu = await student.all().values("name")
    #templates = Jinja2Templates(directory="templates")
    print(stu)
    return templates.TemplateResponse(
        "index.html",
        {
            "request":request,
            "students":stu
        }
    )

@api_student.get("/")
async def get_alllstudent():
    # students = await Student.filter(name__icontains='a').values("name", "clas__name")
    # print("students", students)
    # for i in students:
    #print(i)
    #
    # rain = await Student.get(name='rain')
    # print(rain, type(rain))
    # print(rain.sno)
    stu = await student.all()
    for st in stu:
        print(st.name)
        print(st.sno)

    #stu = await student.filter(name="风间雄二")
    #get返回模糊类型对象
    #stu = await student.get(id=2)
    #__gt,__lt,__range,__in 模糊查询
    #stu = await student.filter(sno__gt=2) 对象，返回为json
    #values查询,只拿指定字段，结果是字典
    #stu = await student.all().values("name")
    return {"查询所有人":stu}
class stuin(BaseModel):
    name : str
    pwd : str
    sno : int
    # 一对多的关系 rel反向查询用
    Clas : int

    # 多对多
    courses : List[int]=[]
    @field_validator("name")
    @classmethod
    def name_must_alpha(cls,value):
        assert value.isalpha() ,"名字必须是字母"
        return value

    @field_validator("sno")
    @classmethod
    def sno_gt(cls, value):
        assert value>0 and value <1000,"学号应该大于0小于1000"
        return value


#添加
@api_student.post("/")
def add_student(studentin:stuin):
    #两种方法
    stu=student(name=studentin.name,pwd=studentin.pwd,sno=studentin.sno,Clas=studentin.Clas)
    stu.save()

    stu = student.creatr(name=studentin.name,pwd=studentin.pwd,sno=studentin.sno,Clas=studentin.Clas)
    return {}


@api_student.get("/{id}")
def get_student(id):
    return {}


@api_student.put("/{id}")
def update_student(id):
    return {}


@api_student.delete("/{id}")
def delete_studnet():
    return {}

