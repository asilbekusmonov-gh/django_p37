from django.db.models import Model, ForeignKey, CASCADE, TextField, FloatField, SlugField
from django.db.models.fields import CharField, IntegerField, DateField


class University(Model):
    name = CharField(max_length=100)
    established_years = IntegerField(default=1935)
    description = TextField(default='')
    class Meta:
        verbose_name_plural = 'universities'

    def __str__(self):
        return f' {self.name}'


class Student(Model):
    first_name = CharField(max_length=100)
    last_name = CharField(max_length=100)
    university = ForeignKey(University, CASCADE)
    def full_name(self):
        return f'{self.first_name} {self.last_name}'

