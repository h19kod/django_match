from django.db import models


class Match(models.Model):
    opponent = models.CharField(max_length=100, verbose_name="الخصم")
    result = models.CharField(max_length=50, verbose_name="النتيجة")
    match_date = models.DateField(verbose_name="تاريخ المباراة")
    competition = models.CharField(max_length=100, verbose_name="البطولة")

    class Meta:
        ordering = ['-match_date']
        verbose_name = "مباراة"
        verbose_name_plural = "المباريات"

    def __str__(self):
        return f"ريال مدريد {self.result} ضد {self.opponent} — {self.match_date}"