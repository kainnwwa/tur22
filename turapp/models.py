from django.db import models

class Tour(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название тура")
    description = models.TextField(verbose_name="Описание")
    price = models.IntegerField(verbose_name="Цена (руб)")
    duration = models.IntegerField(verbose_name="Длительность (дней)")
    level = models.CharField(max_length=50, verbose_name="Сложность", default="Средний")
    country = models.CharField(max_length=100, verbose_name="Страна", default="Россия")
    

    photo = models.ImageField(
        verbose_name="Фото", 
        upload_to='tours/',  
        blank=True,          
        null=True            
    )
    
    def __str__(self):
        return f"{self.title} - {self.price} руб"
    
    class Meta:
        verbose_name = "Тур"
        verbose_name_plural = "Туры"
        ordering = ['-id']
       
    

