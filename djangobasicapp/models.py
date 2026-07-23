from django.db import models

# Create your models here.
# สร้าง Model สำหรับเก็บข้อมูลในฐานข้อมูล

##ข้อมูลประชากร
class Person(models.Model):
    ##ทำหน้าที่เหมือนตาราง columns, Row
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    date = models.DateField(auto_now_add=True)  ##เก็บวันที่สร้างข้อมูล


    ###ฟังก์ชันแสดงชื่อของ Model
    ##ฟังก์ชันนี้จะทำให้เวลาเราเรียกใช้ Model Person ใน Admin หรือใน Shell ของ Django จะเห็นชื่อของบุคคลแทนที่จะเป็น Object Person
    def __str__(self):
        return self.name + " อายุ: " + str(self.age) + " ปี" + " วันที่บันทึก: " + str(self.date)
