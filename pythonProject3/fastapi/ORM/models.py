#选课系统

from tortoise.models import Model
#字段
from tortoise import fields


class student(Model):
    #pk是主键的意思
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=32, description="姓名")
    pwd = fields.CharField(max_length=32, description="密码")
    sno = fields.IntField(description="学号")
    #一对多的关系 rel反向查询用
    Clas = fields.ForeignKeyField("models.Clas", related_name="students")

    #多对多
    courses = fields.ManyToManyField("models.Course", related_name="students")


class Course(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=32, description="课程名称")
    teacher = fields.ForeignKeyField("models.teacher")


class Clas(Model):
    name = fields.CharField(max_length=32, description="班级名称")


class teacher(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=32, description="老师名称")
    pwd = fields.CharField(max_length=32, description="密码")
    tno = fields.IntField(description="老师名字")
